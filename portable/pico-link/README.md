# PicoLink 0.6.3 · Windows x64

[포터블 ZIP](pico-link-0.6.3-windows-x64.zip?raw=1) · [SHA-256](pico-link-0.6.3-windows-x64.zip.sha256)

[Dashboard Work 텔레그램 대화창](https://github.com/kojaeeon/dashboard/commit/1c706a19976f09ddf73f81413504796bcc99193d)에서 필요할 때만 최근 100건을 읽고 직접 쓴 텍스트를 보낼 수 있습니다. Windows는 봇 토큰을 쓰거나 인터넷에 직접 접속하지 않고 기존 PL5 데이터 COM을 사용합니다. `QUEUED`는 Pi 접수이며 텔레그램 최종 발송이 아닙니다.

1. [Pi 중계·대화 기록 설정](https://github.com/kojaeeon/kja_pi/blob/cc7b8d38380cd8c7965e66cdd9252ce8532b28b8/docs/telegram-relay.md)대로 Pi 웹에서 `KJA_TELEGRAM_CHAT_HISTORY=1`을 설정합니다. 기본 OFF이며 설정 이후 기록만 표시합니다.
2. Pico의 기존 `usb_outbox.py`를 백업하고 [최신 파일로 교체](https://github.com/kojaeeon/kja_pi/blob/cc7b8d38380cd8c7965e66cdd9252ce8532b28b8/docs/pl5-wire.md)합니다. 새 COM이나 UF2 재설치는 필요 없습니다.
3. ZIP을 풀어 Dashboard에 PicoLink 0.6.3 EXE 경로와 기존 데이터 COM을 지정합니다. 대화 확인만 할 때 PC 명령 수신과 `telegram-watch`는 필요 없습니다.

기존 파일 전송·AI·Work 자동 알림·Script 신호는 유지됩니다. [Windows 소스](https://github.com/kojaeeon/rust_toy/commit/58326e21f9cf1d4e6f3fe47550a94ebf4a04eda2) · [이전 0.6.2 ZIP](pico-link-0.6.2-windows-x64.zip?raw=1)

Windows x64 빌드와 ZIP 검증은 완료했습니다. 운영 Pi·실물 COM·실제 텔레그램은 미검증입니다. Dashboard ZIP은 이 배포에 포함되지 않습니다.
