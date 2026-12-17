# PicoLink 0.6.2 · Windows x64

[포터블 ZIP](pico-link-0.6.2-windows-x64.zip?raw=1) · [SHA-256](pico-link-0.6.2-windows-x64.zip.sha256)

Pi 웹에 공개한 작업 키를 텔레그램 `/list`로 확인하고 `/run ods.prepare`처럼 대기 신호를 보낼 수 있습니다. PicoLink는 신호만 로컬에 기록하고, [Dashboard Script](https://github.com/kojaeeon/dashboard/commit/d115e71a840bade363281b46629021fcc3cd3289)에서 수동 확인 후 실행합니다. 실제 PC 파일 목록, 경로, 명령문이나 실행 인수는 봇에 노출하지 않습니다.

1. [Pi 웹 설정](https://github.com/kojaeeon/kja_pi/blob/0998b1b1e03887be738338e5f33fdc88de7a699b/docs/telegram-relay.md)에서 `KJA_TELEGRAM_SCRIPT_ALIASES`로 공개할 작업 키를 등록하세요. 이미 PL5가 되는 Pico 펌웨어는 그대로 사용합니다.
2. Windows에서 PicoLink 0.6.2로 교체한 뒤 기존 데이터 COM에서 `telegram-on`과 `telegram-watch`를 실행하세요. 명령 수신 기본값은 OFF입니다.
3. Dashboard도 업데이트한 뒤 Script → 신호 대기함에서 로컬 파일을 선택·확인하세요. Dashboard ZIP은 이 배포에 포함되지 않습니다.

기존 파일 전송·AI·Windows 알림·Dashboard 파이프라인 알림은 유지됩니다. [Windows 소스](https://github.com/kojaeeon/rust_toy/commit/4288e18a2261d8af91af137a96ea770f99f83a63) · [이전 버전](pico-link-0.6.1-windows-x64.zip?raw=1)

Windows x64 빌드와 ZIP 검증을 통과했습니다. 실물 COM·실제 텔레그램 연결은 미검증입니다.
