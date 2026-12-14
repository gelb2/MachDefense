# MachDefense 전수조사 — 2026-12-05

2026-12-05 사용자 지시에 따라 작업 종료 위생 기준으로 MachDefense를 조사했다. 기준 커밋은 develop `c677c76`이다. 이번 작업은 문서만 추가하며 코드·에셋·수치를 바꾸지 않았다.

## 로컬 잔여물 정리

| 항목 | 조사 시점 | 정리 후 | 처리 |
| --- | --- | --- | --- |
| 작업 폴더 미커밋 | 38건(`fix/hud-title-presentation`) | 0 | `preserve/working-tree-20261205-fix-hud-title-presentation`으로 보존하고 작업 폴더를 main으로 돌렸다. |
| 워크트리 | 5개 | 0 | 미커밋 변경은 `preserve/` 브랜치로 보존하고, 로컬 커밋은 해당 브랜치로 올린 뒤 지웠다. |
| 로컬에만 있던 커밋 | 8개 | 0 | 해당 브랜치를 GitHub에 올렸다. |
| stash | 0 | 0 | 보존용 stash는 브랜치로 올린 뒤 지웠다. |
| 로컬 main | 원격보다 1 앞섬 | 0 | 정본 지침 커밋 `f814624`를 `docs/work-hygiene-20261205`로 올리고 PR #38을 만든 뒤 로컬 main을 `origin/main`에 맞췄다. |

## 빌드와 검사

| 항목 | 결과 | 비고 |
| --- | --- | --- |
| 코어 빌드 | 통과 | `cmake --build .local/source-build` |
| 코어 검사 | 58개 중 55개 통과 | `AircraftAudit`, `Level10HUDSweep`, `AircraftCampaign`이 실패한다. v0.8.6(`3c8a527`)에서도 같은 3개가 실패한다. 저장소 밖 경로를 읽지 않는다. |
| 모듈 경계 | 통과 | `tools/check_modules.py` |
| 문서 연결 | 통과 | `tools/document_contract.py check`. 구조 검사이며 의미 일치를 증명하지 않는다. |
| 원본 IPA 차단 | 통과 | `tools/original_guard.py` |
| iOS 시뮬레이터 빌드 | 통과 | 저장소에 커밋된 Xcode 프로젝트 기준. main `450b448`에서 확인했고 그 뒤 코드 변경은 없다. |
| Android 정식·치트 Debug | 통과 | main `450b448`에서 확인했다. |

확인하지 않은 범위: 실기기 실행, 웹·Tauri 빌드, `tools/run_apple_sweep.py` 전체·장시간 검사, 원작과의 시각·성능 대조.

## 정본과 코드가 어긋난 곳

1. `docs/development.md`는 `Apple/generate-projects.sh`로 프로젝트를 다시 만들라고 안내한다. 지금 이 명령으로 다시 만든 프로젝트는 `Sources/Core/Simulation/AlliedAircraft.hpp`와 `Sources/Core/Validation/AlliedAircraft.hpp`가 같은 위치로 복사돼 빌드가 실패한다. 커밋된 프로젝트로는 빌드된다.
2. GitHub의 저장소 검사는 코어 검사(`ctest`)를 실행하지 않는다. 위 3개 실패가 자동 검사 결과에 드러나지 않는다.

## 미완료 작업

`docs/usability-todo.md`의 정리표에 14개 과제가 있다. PWA 업데이트(1번)만 완료로 표시돼 있고, Mac 전장 스크롤·키보드, 생산 목록 순서 편집, 길찾기·포탑 좌표, 실제 틱과 셀 생산량, 크레딧·셀 1.25배 검토, 긴급지원 장기 난이도, 타이틀·메뉴 확장 그림, iPad·데스크톱 확대 비율, 월드와 HUD 표시 범위, 크로스파이어 락온, 실제 출력음 대조, 성능·메모리 장기 비교가 남아 있다. 헬기 작업은 [미완료 경위서](evidence/aircraft-work-failure-20261109.md)의 남은 항목을 따른다.

## 미병합 브랜치와 처리 계획

| 브랜치 | 내용 | develop 병합 | 처리 계획 |
| --- | --- | --- | --- |
| `docs/crossfire-lockon-next` | 크로스파이어 락온·탭 발사 후속 TODO 19줄 | 충돌 없음 | develop PR로 올린다. develop·main은 소유자 승인이 필요하다. |
| `fix/f15-cluster-cap-95` | F-15 공습 상한 95% 조정, 3파일 | 충돌 | 게임 수치 변경이라 사용자 결정 전에는 병합하지 않는다. 승인되면 develop 위로 다시 맞춰 PR한다. |
| `feat/ah10-atlas-20261109` | AH-10 부품 텍스처 공유 | 충돌 | 11월 9일 헬기 작업. 경위서에 미완료로 기록돼 있다. 재작업 기준으로 쓸지 폐기할지 사용자 결정 전까지 보존한다. |
| `feat/ah10-upgrades-20261109` | AH-10 레벨별 장갑·무장 외형 | 충돌 | 위와 같다. |
| `feat/scout-base-20261109` | 스카웃 기본 장갑·후방 무장 외형 | 충돌 | 위와 같다. |
| `chore/post-release-hygiene` | 11월 6일 배포 상태·남은 작업 문서 정리 6커밋 | 충돌 | 현재 문서와 대조해 아직 유효한 내용만 옮긴 뒤 지운다. |
| `docs/github-manuscripts-20261106` | 복원 원고 초안·편집 기록 | 충돌 | 공개 원고와 대조해 남은 원고만 옮긴 뒤 지운다. |
| `fix/hud-title-presentation` | 11월 5일 HUD 롤백·타이틀 이음새 기록 | 충돌 | 아래 보존 브랜치와 함께 대조한 뒤 지운다. |
| `preserve/working-tree-20261205-fix-hud-title-presentation` | 위 브랜치 위의 미커밋 문서 정리 38건 | 충돌 | 위와 같다. |
| `preserve/worktree-source-20261205` | PWA 배포 무결성 검사 작업 7건(`release-integrity.js` 등) | 충돌 | 현재 `Distribution/Web`의 무결성 구현과 대조해 옮기거나 폐기한다. |
| `preserve/worktree-enemy-airstrike-art-20261205` | 적 공습 아트 조사 문서와 TODO 수정 | 충돌 | develop 위로 다시 맞춰 PR한다. |

지운 브랜치는 3개다. `feat/cheyenne-salvo-clock-20261109`와 `research/web-reference-save-transfer`는 develop에 없는 변경이 0건이었다. `preserve/worktree-enemy-airstrike-20261205`에는 로컬 이미지 경로를 끌어다 놓은 Finder 텍스트 조각 하나만 들어 있었다.

## 승인 대기

develop·main은 저장소 소유자만 갱신하도록 막혀 있다. 다음 PR은 검사를 통과했지만 소유자가 병합해야 한다.

- [#37 로컬 잔여물 금지 지침](https://github.com/gelb2/MachDefense/pull/37)
- [#38 작업 종료 위생 정본 지침](https://github.com/gelb2/MachDefense/pull/38)
