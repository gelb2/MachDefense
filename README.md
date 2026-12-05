# MachDefense

원본 MachDefense를 현대 기기에서 실행하도록 복원하기 위한 비공개 개발 저장소다. HeavyMach 1에서 사용한 원본 분석·호환 실행·소스 재구현·비교 검증 절차를 적용한다.

위메이드 1.0.3을 기준으로 C++ 게임 코어와 iPhone·iPad 유니버설 앱을 재개발했다. 정식·치트 앱을 두 기기에 설치했고, 80미션 진행·저장, 전체 강화 구매·무장 자동검사와 기기 실행을 확인했다. 공용 모듈·오디오 수정·반복 긴급지원은 develop에 병합했다. 검사별 조건과 남은 범위는 [현재 상태](docs/current-status.md)에 있다.

현재는 HUD 위 월드 누락과 전체 해금 유닛의 생산 목록 접근을 조사한다. HUD 에셋 수정은 보류했다. 타이틀의 희미한 경계선과 이동 정체 등도 남아 있다. Android·웹/PWA·Tauri Mac과 한 줄 복원 코드, 기지·포탑·필살기 10레벨 확장은 후속 과제다. 이 저장소에 해당 플랫폼 앱이 완성된 것은 아니다.

[소스 재개발 계획](docs/source-reimplementation-plan.md) · [현재 검사 결과](docs/current-status.md) · [호환 실행판 빌드](Compatibility/README.md)

- [현재 인계](HANDOVER-CURRENT.md) · [문서 목차](docs/README.md) · [남은 작업](docs/usability-todo.md)
- [트러블슈팅: 오디오 컨텍스트와 기관총 프레임 드랍](docs/troubleshooting.md)
- [복원 계획](docs/restoration-plan.md) · [원본 명세](docs/source-provenance.md) · [스킬과 출처](docs/skills.md)
- [작업 환경 설정](docs/development.md) · [저장소 규칙](docs/repository-management.md)

원본 IPA는 이 저장소와 GitHub에 포함하지 않는다. 비공개 상태는 별도 공개 지시까지 유지한다.
