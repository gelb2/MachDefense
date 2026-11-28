#!/usr/bin/env python3
"""Record and verify MachDefense source, Wasm assets, and published PWA bytes."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


# Adapted from the GameDev hub's existing PWA release checker.
GAME = "MachDefense"
PACKAGE_FILES = {
    "index.html", "style.css", "app.js", "storage.js", "audio.js", "manifest.webmanifest",
    "icon.png", "title.jpg", "social-preview.jpg", "game.js", "game.wasm", "game.data",
}
PACKAGE_METADATA = {"sw.js", "asset-manifest.json", "build.json"}
ASSET_FOLDERS = ("Images", "Generated", "Tables", "RawData", "Audio")

NUMBER = r"\d+(?:\.\d+)?(?:e\+?\d+)?"
ENTRY = re.compile(
    r'(?:"filename"|filename):\s*("(?:[^"\\]|\\.)*"),\s*(?:"start"|start):\s*('
    + NUMBER + r'),\s*(?:"end"|end):\s*(' + NUMBER + r')'
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_record(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Not a regular release file: {path}")
    with path.open("rb") as stream:
        return {"bytes": path.stat().st_size, "sha256": hashlib.file_digest(stream, "sha256").hexdigest()}


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def safe_path(name):
    path = PurePosixPath(name)
    if path.is_absolute() or any(part in ("", ".", "..") for part in name.split("/")) or "\\" in name:
        raise ValueError(f"Invalid release path: {name}")
    return path


def material_files(roots):
    files = {}
    for root, mount in roots:
        if not root.is_dir():
            raise ValueError(f"Missing asset root: {root}")
        for path in sorted(root.rglob("*")):
            if path.is_dir():
                continue
            name = f"{mount}/{path.relative_to(root).as_posix()}"
            safe_path(name)
            if name in files:
                raise ValueError(f"Duplicate asset input: {name}")
            files[name] = file_record(path)
    return files


def package_assets(loader, payload, inventory, mount):
    data = payload.read_bytes()
    offset = 0
    for entry in ENTRY.finditer(loader):
        name, start, end = json.loads(entry[1]), int(Decimal(entry[2])), int(Decimal(entry[3]))
        if not name.startswith("/" + mount + "/") or not offset == start <= end <= len(data):
            raise ValueError(f"Invalid package offset or mount: {payload.name} {name}")
        key = name[1:]
        safe_path(key)
        if key in inventory:
            raise ValueError(f"Duplicate packed asset: {key}")
        inventory[key] = {"bytes": end - start, "sha256": digest(data[start:end])}
        offset = end
    if offset != len(data) or not offset:
        raise ValueError(f"Data package is not fully described: {payload.name}")


def release_files(root, cheat):
    manifest = json.loads((root / "asset-manifest.json").read_text())
    version = manifest["version"]
    if not re.fullmatch(r"[0-9a-f]{16}", version):
        raise ValueError(f"Invalid build version: {version}")
    if manifest["cheat"] is not cheat or json.loads((root / "build.json").read_text()) != {
        "version": version, "cheat": cheat,
    }:
        raise ValueError("The requested edition, build marker, and asset manifest disagree")

    worker = (root / "sw.js").read_text()
    worker_version = re.search(r"^const VERSION='([^']+)'", worker, re.M)
    worker_manifest = re.search(r"^const MANIFEST=(.+);$", worker, re.M)
    if not worker_version or worker_version[1] != version or not worker_manifest or (
        json.loads(worker_manifest[1]) != manifest
    ):
        raise ValueError("The service worker and asset manifest disagree")

    entries = manifest["files"]
    if len(entries) != len(PACKAGE_FILES) or {entry["url"] for entry in entries} != PACKAGE_FILES:
        raise ValueError("Unexpected or missing product files")

    files = {name: file_record(root / name) for name in PACKAGE_METADATA}
    for entry in entries:
        name = entry["url"]
        expected = {"bytes": entry["size"], "sha256": entry["sha256"]}
        if file_record(root / name) != expected:
            raise ValueError(f"Invalid release entry: {name}")
        files[name] = expected
        parts = entry.get("parts", [])
        if bool(parts) != (name == "game.data"):
            raise ValueError(f"Unexpected chunk layout: {name}")
        if not parts:
            continue
        payload = hashlib.sha256()
        length = 0
        for part in parts:
            path = part["url"]
            if path != f"chunks/{part['sha256']}.bin" or not re.fullmatch(r"chunks/[0-9a-f]{64}\.bin", path):
                raise ValueError(f"Invalid resource chunk name: {path}")
            chunk = root / path
            record = file_record(chunk)
            if record != {"bytes": part["size"], "sha256": part["sha256"]}:
                raise ValueError(f"Invalid resource chunk: {path}")
            data = chunk.read_bytes()
            files[path] = record
            length += len(data)
            payload.update(data)
        if {"bytes": length, "sha256": payload.hexdigest()} != expected:
            raise ValueError("The chunks do not assemble into the verified game.data")
    return version, files


def record(args):
    source, package = args.source.resolve(), args.package.resolve()
    if git(source, "diff", "--name-only") or git(source, "ls-files", "--others", "--exclude-standard"):
        raise ValueError("Record only an isolated, index-matching source tree")
    tree = git(source, "write-tree")
    cmake = (source / args.build / "CMakeCache.txt").read_text()
    configuration = dict(re.findall(
        r"^((?:CMAKE_(?:BUILD_TYPE|CXX_COMPILER|HOME_DIRECTORY)|MD_WEB_CHEAT):[^=]+)=(.*)$",
        cmake, re.M,
    ))
    if Path(configuration["CMAKE_HOME_DIRECTORY:INTERNAL"]).resolve() != source / "Web":
        raise ValueError("The build belongs to a different source checkout")
    if configuration["CMAKE_BUILD_TYPE:STRING"] != "Release":
        raise ValueError("Release verification requires the Release build preset")
    cheat = args.edition == "validation"
    if configuration["MD_WEB_CHEAT:BOOL"] != ("ON" if cheat else "OFF"):
        raise ValueError("The build edition does not match the requested edition")

    approved = material_files((source / "Resources" / name, "assets/" + name) for name in ASSET_FOLDERS)
    packaged = {}
    package_assets((package / "game.js").read_text(), package / "game.data", packaged, "assets")
    if len({name.casefold() for name in packaged}) != len(packaged):
        raise ValueError("Case-insensitive duplicate asset paths")
    if approved != packaged:
        mismatch = sorted(name for name in approved.keys() | packaged.keys()
                          if approved.get(name) != packaged.get(name))
        raise ValueError(f"{len(mismatch)} source asset paths differ: {', '.join(mismatch[:8])}")
    version, files = release_files(package, cheat)
    result = {
        "game": GAME, "edition": args.edition, "tree": tree,
        "baseCommit": git(source, "rev-parse", "HEAD"), "version": version,
        "configuration": configuration, "compiler": args.compiler,
        "files": files, "assets": approved,
    }
    args.receipt.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"{GAME} {version}: {len(files)} release files, {len(approved)} mounted assets, tree {tree}")


def verify(args):
    receipt = json.loads(args.receipt.read_text())
    if receipt["game"] != GAME or receipt["edition"] not in {"normal", "validation"}:
        raise ValueError("Expected a MachDefense PWA build record")
    if not (args.package or args.url):
        raise ValueError("Supply --package or --url to verify release files")
    commit = git(args.source, "rev-parse", "--verify", "--end-of-options", args.commit + "^{commit}")
    if git(args.source, "rev-parse", commit + "^{tree}") != receipt["tree"]:
        raise ValueError("Release commit does not match the recorded build tree")
    if args.package:
        version, files = release_files(args.package, receipt["edition"] == "validation")
        if version != receipt["version"] or files != receipt["files"]:
            raise ValueError("Release files differ from the verified build")
    if args.url:
        if urlsplit(args.url).scheme != "https" or receipt["edition"] != "normal":
            raise ValueError("Public verification requires HTTPS and a normal build record")

        def check(item):
            name, approved = item
            safe_path(name)
            request = Request(args.url.rstrip("/") + "/" + quote(name), headers={"Cache-Control": "no-cache"})
            hash_ = hashlib.sha256()
            length = 0
            with urlopen(request, timeout=45) as response:
                while chunk := response.read(256 * 1024):
                    hash_.update(chunk)
                    length += len(chunk)
            if {"bytes": length, "sha256": hash_.hexdigest()} != approved:
                raise ValueError(f"Public release file mismatch: {name}")

        with ThreadPoolExecutor(max_workers=4) as workers:
            list(workers.map(check, receipt["files"].items()))
    print(f"{GAME} {receipt['version']}: verified commit {commit} and {len(receipt['files'])} files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="operation", required=True)
    capture = sub.add_parser("record")
    capture.add_argument("source", type=Path)
    capture.add_argument("package", type=Path)
    capture.add_argument("build", type=Path)
    capture.add_argument("edition", choices=("normal", "validation"))
    capture.add_argument("receipt", type=Path)
    capture.add_argument("--compiler", required=True)
    check = sub.add_parser("verify")
    check.add_argument("source", type=Path)
    check.add_argument("receipt", type=Path)
    check.add_argument("commit")
    check.add_argument("--package", type=Path)
    check.add_argument("--url")
    args = parser.parse_args()
    try:
        (record if args.operation == "record" else verify)(args)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Release verification failed: {error}\n")


if __name__ == "__main__":
    main()
