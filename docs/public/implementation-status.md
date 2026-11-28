# 현재 구현 상태

<!-- language-nav:start -->
[한국어](implementation-status.md) | [English](../en/public/implementation-status.md)
<!-- language-nav:end -->

## 현행 배포 v0.8.6

| 플랫폼 | 제공물과 확인 범위 |
|---|---|
| 웹·PWA | 빌드 `752b59b650ab7d90`. Chrome과 WebKit에서 갱신, 저장 보존, 오프라인 실행을 확인했다. |
| Android | v0.8.6(14) 정식·치트 APK를 개발 인증서로 서명했다. 이전 APK와 같은 인증서를 사용한다. |
| Tauri Mac | macOS 14 이상 Apple Silicon용 앱이다. 설치 파일과 서명된 업데이트 패키지를 제공한다. |
| iOS·iPadOS | Xcode 프로젝트에서 개발 서명 앱을 빌드한다. v0.8.6 기록에는 iPhone 시뮬레이터 검사가 있다. |

F-15 기체당 피해는 최약체 메크 최대 체력의 125%, Su-33은 최약체 헬기 최대 체력의 180%가 상한이다. Su-33 레이저 굵기는 레이저포탑과 같다. 크로스파이어는 자동 락온한 적을 탭해 발사할 수 있다.

[릴리스와 다운로드](https://github.com/gelb2/MachDefense/releases/tag/v0.8.6) · [설치 안내](build-and-install.md) · [추가 기능](features.md) · [검증 기록](../current-status.md#현행-배포--v086)

## v0.7 확인 기록 — 2026년 11월

11월 10일 main·운영 웹·iPhone 설치본에 반영한 후속 핫픽스까지 포함한다. [v0.7 릴리스](https://github.com/gelb2/MachDefense/releases/tag/v0.7)

| 영역 | 구현과 확인 범위 |
|---|---|
| iOS·iPadOS | 공용 게임 코어를 쓰는 유니버설 앱. iPhone에 v0.7 및 후속 체력·가격 수정본 Release 0.7(7)을 설치했다. iPad의 기존 v0.6 강화·구매·복원·생산 HUD 검사와 후속 iPhone 설치 범위는 구분한다. |
| Android | 같은 C++ 코어·자원을 쓰는 네이티브 앱. v0.7 정식·치트 개발용 서명 APK를 제공한다. Galaxy의 헬기 40레벨 검사 기록이 있다. 태그의 배포 APK가 이후 main 핫픽스까지 포함한다고 서술하지 않는다. |
| 웹·PWA | GitHub Pages 배포. v0.7 뒤 강화 목록 겹침과 샤이엔·벨루가 체력/가격을 수정했다. 정식 빌드 f9f26e94f1d4e3d6의 테이블 일치·구버전 갱신·저장 보존·오프라인 재실행을 확인했다. |
| Tauri Mac | macOS 14+ Apple Silicon 앱 v0.7.0. 같은 웹 게임을 사용한다. WKWebView 미션·복귀, 파일 저장·종료·서명된 업데이트 패키지 검사를 수행했다. Mac 앱은 ad-hoc 서명이다. |
| 원작 기능 | 80미션, 생산·전투·강화·특수공격·승패·보상·5슬롯 저장. |
| 추가 기능 | 30/45/60초 반복 긴급지원, 10레벨 강화, 전체 설치 목록 스크롤, 레이저 포탑 해금·소급 지급, 채택 타이틀 외곽. |
| 헬기 4종 | 스카웃·샤이엔·벨루가·AH-10, Lv.1–10·기체별 무장·긴급회피·채프/플레어를 출시했다. 외형과 개선 과제는 미완성이며 선택 사용을 권장한다. |
| 진행도 이전 | 서버·계정 없이 공용 MD1 코드로 전체 5슬롯 복원. 추가 레벨을 받는 앱은 v0.4 이상이 필요하다. |

## 후속 핫픽스

강화 목록과 상세창이 겹쳐 마지막 행의 유닛을 선택할 수 없던 문제를 수정했다. 긴 화면에는 전체 행을 표시하고, 작은 화면·가로 화면에서는 목록 안에서 스크롤한다. [구현과 웹 치트 검사](../evidence/upgrade-layout-hotfix-20261110.md).

샤이엔 체력은 같은 레벨 플라즈마 메크의 85%, 벨루가는 플라즈마 메크·탱커 중간값으로 조정했다. 구매 셀·각 단계 강화 크레딧은 모두 25% 낮췄다. Lv.7 HP는 각각 1,700·3,800이다. [Lv.1–10 수치와 검사](../evidence/aircraft-hp-price-hotfix-20261110.md). 후속 iPhone 설치에서 서명·실행 테이블을 대조했고 기존 진행 필드를 보존했다. [운영 웹·설치 대조](../evidence/sass-guide-refresh-20261111.json).

## 남아 있는 범위

헬기 개선은 Mach 시리즈 전체 복원을 우선하기 위해 보류했다. 샤이엔 새 외형·에셋 미적용, 도색·질감·입체감·선회·표적 접근/사거리·성능 과제가 남아 있다. 출시 전 코어 검사는 58개 중 56개 통과, AircraftAudit·AircraftCampaign 2개 실패였다. 후속 일부 검사 통과를 전체 해결이나 미술 승인으로 바꾸지 않는다. [출시 전 검사](../evidence/v07-release-20261110.md) · [현재 원고](unease-and-typewriters.md).

크로스파이어 자동 락온과 탭 발사는 v0.8.3에 포함된다. [사용법](features.md#크로스파이어-자동-락온). iPad 개선, 생산 목록 순서 편집·길찾기와 장시간·기기별 성능/음향 검사는 남아 있다. 과거 검사 수치는 당시 기기·빌드와 함께 [검사 결과](validation.md)에서 읽는다. [남은 과제](roadmap.md)

[게임 소개](../../README.md) · [문서 목차](README.md) · [Sass 집필 안내](../editorial/sass-publication-guide.md)
