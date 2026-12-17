# PicoLink 0.6.1 · Windows x64

[포터블 ZIP](pico-link-0.6.1-windows-x64.zip?raw=1) · [SHA-256](pico-link-0.6.1-windows-x64.zip.sha256)

0.6.1은 [Dashboard Work 파이프라인 알림](https://github.com/kojaeeon/dashboard/commit/078d7cc045467a8939a8928d9c8ffbfb04ea7f56)을 위한 전용 `telegram-pipeline` 명령을 추가합니다. 정해진 이름·시작 시각·상태 또는 고정 테스트 문구만 받아 기존 데이터 COM의 PL5로 전달합니다. `QUEUED`는 텔레그램 도착이 아닌 **Pi 접수**입니다.

- [Pi 웹·Pico PL5 설정 안내](https://github.com/kojaeeon/kja_pi/blob/8a9a077bf0464693caa37b0b8e67869c85a35086/docs/telegram-relay.md). PL5를 이미 구성했다면 Pi·Pico를 다시 업데이트하지 않아도 됩니다.
- ZIP을 풀고 Dashboard의 Work 알림 설정에서 기존 데이터 COM을 선택하세요. EXE 경로는 `DASHBOARD_TELEGRAM_PICO_LINK_EXE`, 포터블 `pico_link_exe` 또는 기존 AI Chat 연결 설정을 사용합니다. Dashboard는 별도로 업데이트해야 합니다.
- 기존 파일 전송·AI·텔레그램 수동 전송 및 수신 기능은 그대로입니다.

[Windows 소스](https://github.com/kojaeeon/rust_toy/commit/d02ca27ee77206e59d743226585b158ea0f92c00) · [이전 0.6.0 ZIP](pico-link-0.6.0-windows-x64.zip?raw=1)

Windows x64 빌드와 ZIP 무결성 검증을 통과했습니다. 실물 COM·실제 Telegram 봇 연결은 미검증입니다.
