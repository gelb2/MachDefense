# 릴리스 절차

## 문서 갱신

문서와 검증 절차만 바꿀 때는 작업 브랜치에서 develop을 거쳐 main에 병합한다. 새로 빌드한 산출물을 운영판과 대조한다. 파일이 모두 같으면 기존 앱 버전·태그·GitHub Release와 운영 PWA를 사용한다. GitHub main에서 바뀐 문서와 링크를 다시 확인한다.

## 네이티브 테스터 배포

Firebase의 정식·치트 앱 등록과 서명은 [정본의 네이티브 배포 항목](canonical.md#firebase-네이티브-앱-배포) 및 [TODO](usability-todo.md#native-app-distribution)를 따른다. Firebase 테스터 배포와 기기의 설치 결과를 각각 기록한다.

## 제품 릴리스

1. 최신 원격 main·develop을 가져와 사용자 변경과 작업 브랜치의 차이를 확인한다.
2. 작업 브랜치를 develop에 병합하고 변경 내용과 실제 검사 결과를 한국어·영어 변경 이력에 적는다. README의 버전 배지와 최신 릴리스 링크를 갱신한다. 앱 내부 버전과 Git 태그가 다르면 둘을 적는다.
3. develop을 main에 병합하고 그 병합 커밋에 주석 태그를 붙인다. 기존 태그는 처음 발행한 커밋을 가리킨다.
4. 로컬 훅의 원본 패키지·비밀값·브랜치·공개 상태 검사를 거쳐 원격 main·develop·태그를 확인한다.
5. GitHub Release는 한국어·영어로 작성한다. 해당 버전의 문서를 연결할 때는 태그 고정 URL을 쓴다. 설치 파일의 SHA-256과 서명 종류를 기록한다.
6. 원격 태그와 Release 본문·첨부 파일·README 링크를 다시 확인한다.

이 저장소는 2026-11-06 사용자 지시로 공개했다. 원본 게임 패키지와 사용자 저장 파일은 릴리스에서 제외한다.

## PWA 배포 검사

[웹 빌드 절차](../Web/README.md#빌드)로 같은 소스에서 정식·치트판을 각각 Release 설정으로 빌드하고 패키징한다. 정식판은 `build/web-normal/dist`를 사용한다. 의존성은 [웹 검사 절차](../Web/README.md#검사)에 따라 설치한다.

1. 치트판에서 변경된 전투 조건을 재현한다. 정식판에서도 게임을 시작해 치트 명령의 접근이 차단되는지 확인한다.
2. Chrome과 WebKit에서 정식 패키지의 갱신 검사를 실행한다. 첫 슬롯이 활성인, 폐기 가능한 정상 시험 저장을 준비한다. 갱신과 오프라인 재실행 뒤 저장 보존, 손상된 새 자원 거부, 바뀐 데이터 조각만 다운로드하는지 확인한다. 기존 운영판에서 바로 갱신하는 검사도 수행한다. [운영판 갱신 검사](../Web/tests/release-update.mjs)
3. Python 3.11 이상에서 빌드 기록을 만든다. 빌드에 쓴 소스와 Git 인덱스의 파일이 같아야 한다. Emscripten에 넣은 자원과 패키지에서 읽은 자원의 경로·크기·SHA-256을 비교한다. 매니페스트, 서비스 워커, 데이터 조각도 확인한다.
4. main 병합 커밋의 파일 트리와 정식 패키지를 빌드 기록에 대조한다. 제품을 새로 배포할 때는 `python3 Web/tools/publish.py`로 GitHub Pages에 올린다. Pages 배포가 끝나면 운영 URL의 모든 패키지 파일을 같은 기록과 대조한다. 문서 갱신 때는 기존 운영 URL과 바로 대조한다.

```sh
node Web/tests/update-integrity.mjs build/web-normal/dist /tmp/md-pwa-chrome.json /path/to/test/MachDefense.sav
MD_BROWSER=webkit node Web/tests/update-integrity.mjs build/web-normal/dist /tmp/md-pwa-webkit.json /path/to/test/MachDefense.sav
python3 Web/tools/verify_release.py record . build/web-normal/dist build/web-normal normal /tmp/md-pwa-release.json --compiler "$(em++ --version | head -n 1)"
python3 Web/tools/verify_release.py verify . /tmp/md-pwa-release.json origin/main --package build/web-normal/dist
python3 Web/tools/verify_release.py verify . /tmp/md-pwa-release.json origin/main --url https://gelb2.github.io/MachDefense/
```

[버전 이력](../CHANGELOG.md) · [저장소 관리](repository-management.md)
