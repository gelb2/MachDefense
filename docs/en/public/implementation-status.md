# Implementation status

<!-- language-nav:start -->
[한국어](../../public/implementation-status.md) | [English](implementation-status.md)
<!-- language-nav:end -->

## Current release v0.8.6

| Platform | Distribution and verification |
|---|---|
| Web / PWA | Build `752b59b650ab7d90`. Chrome and WebKit checks covered updates, save preservation, and offline play. |
| Android | Development-signed regular and cheat APKs for v0.8.6 (14). The release APKs retain the signing certificate used by the previous APKs. |
| Tauri Mac | Apple Silicon app for macOS 14 and later, with an installer and a signed updater package. |
| iOS / iPadOS | Build a development-signed app from the Xcode project. The v0.8.6 record includes an iPhone simulator check. |

The damage cap for one F-15 is 125% of the lowest maximum battle HP in the mech build catalog. For one Su-33, the cap is 180% of the lowest maximum battle HP among helicopters that can be unlocked by that stage. The Su-33 laser has the same width as the Laser Turret beam. Crossfire lets you tap a locked enemy to fire.

[Release and downloads](https://github.com/gelb2/MachDefense/releases/tag/v0.8.6) · [Install](build-and-install.md) · [New features](features.md) · [Verification record (Korean)](../../current-status.md#현행-배포--v086)

## v0.7 validation record — November 2026

This record includes the November 10 follow-up fixes to main, the live web build, and the iPhone installation. [v0.7 release](https://github.com/gelb2/MachDefense/releases/tag/v0.7)

| Area | Implementation and verified coverage |
|---|---|
| iOS / iPadOS | Universal app using the shared game core. The iPhone received v0.7 and the subsequent HP/price revision as Release 0.7(7). Earlier v0.6 iPad upgrade, purchase, recovery, and production-HUD checks are distinct from the later iPhone installation. |
| Android | Native host using the same C++ core and resources. Regular and cheat development-signed v0.7 APKs are available. Galaxy checks cover 40 helicopter levels. Do not describe the tagged APKs as including subsequent main hotfixes. |
| Web / PWA | Deployed on GitHub Pages. Follow-up fixes address upgrade-list overlap and Cheyenne/Beluga HP and prices. Regular build f9f26e94f1d4e3d6 passed runtime-table comparison, updating from an older build, save preservation, and offline relaunch. |
| Tauri Mac | v0.7.0 for macOS 14+ on Apple Silicon, using the same web game. Checks cover WKWebView mission/resume, file saves, exit, and signed update packages. The Mac app uses ad-hoc signing. |
| Original features | 80 missions; production, combat, upgrades, special attacks, victory/defeat, rewards, and 5-slot saves. |
| Additions | Recurring 30/45/60-second emergency resupply, level-10 upgrades, scrolling all installed units, Laser Turret unlock and retroactive grant, and the accepted title-screen extensions. |
| Four helicopters | Scout, Cheyenne, Beluga, and AH-10 were released with Lv.1–10, aircraft-specific weapons, emergency evasion, and chaff/flares. Their appearance and improvement tasks are unfinished; use is optional. |
| Progress transfer | Shared MD1 codes restore all 5 slots without a server or account. Receiving added levels requires v0.4 or later. |

## Follow-up hotfixes

The unit list and detail panel overlapped, preventing selection of the last row. Tall screens now show all rows; small and landscape screens scroll within the list. [Implementation and web cheat-build checks (Korean)](../../evidence/upgrade-layout-hotfix-20261110.md).

Cheyenne HP is 85% of the same-level Plasma Mech, and Beluga HP is the midpoint between the Plasma Mech and Tanker. Purchase-cell costs and every upgrade-credit cost were reduced by 25%. Lv.7 HP is now 1,700 and 3,800 respectively. [Lv.1–10 values and checks (Korean)](../../evidence/aircraft-hp-price-hotfix-20261110.md). The subsequent iPhone installation verified signing and runtime tables while preserving existing progress fields. [Live-web and installation comparison](../../evidence/sass-guide-refresh-20261111.json).

## Remaining work

Helicopter improvements are on hold to prioritize restoring the entire Mach series. Cheyenne’s new appearance/assets remain unapplied, and paint, texture, depth, banking, target approach/range, and performance tasks remain. Pre-release core checks passed 56 of 58 tests; AircraftAudit and AircraftCampaign failed. Later targeted passes do not establish that all issues are resolved or that the artwork was approved. [Pre-release checks (Korean)](../../evidence/v07-release-20261110.md) · [Current essay](unease-and-typewriters.md).

Automatic Crossfire lock-on and tap-to-fire are included in v0.8.3. [How to use it](features.md#automatic-crossfire-lock-on). iPad improvements, production-list reordering, pathfinding, and long-duration/device-specific performance and audio checks remain. Read earlier measurements with their dates, devices, and builds in [validation results](validation.md). [Roadmap](roadmap.md)

[Game overview](../../../README.en.md) · [Documentation](README.md) · [Sass writing guide (Korean)](../../editorial/sass-publication-guide.md)
