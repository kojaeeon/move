# PicoLink 0.6.0 · Windows x64

[포터블 ZIP](pico-link-0.6.0-windows-x64.zip?raw=1) · [SHA-256](pico-link-0.6.0-windows-x64.zip.sha256)

기존 데이터 COM에 **PL5 텔레그램 중계**를 추가합니다. Pi 웹의 중계와 PC의 명령 수신은 별개이고 둘 다 새 설치 기준 기본 OFF입니다. PC에서는 기존 PL3 파일 전송과 PL4 AI 채팅을 계속 사용할 수 있습니다.

1. 포터블 ZIP을 풀고 기존 데이터 COM 번호를 확인합니다.
2. [Pi 웹과 전송 서비스 설정](https://github.com/kojaeeon/kja_pi/blob/8a9a077bf0464693caa37b0b8e67869c85a35086/docs/telegram-relay.md)을 적용합니다. 운영 중인 Pi와 봇은 자동 변경되지 않습니다.
3. [Pico 펌웨어 안내](https://github.com/kojaeeon/kja_pi/blob/8a9a077bf0464693caa37b0b8e67869c85a35086/docs/pl5-wire.md)에 따라 `usb_outbox.py`를 백업·교체합니다. 새 COM이나 UF2 재설치는 필요 없습니다.
4. `pico-link.exe telegram-status --port COM4`로 상태 확인, `telegram-test`로 명시적인 테스트 발송, `telegram-on` 후 `telegram-watch`로 수신할 수 있습니다. `telegram-off`는 PC 수신만 끕니다.

[Windows 소스](https://github.com/kojaeeon/rust_toy/commit/ec3918891d6c7b99695516d0e7f476f8f04bc642) · [이전 0.5.3 ZIP](pico-link-0.5.3-windows-x64.zip?raw=1)

Windows x64 빌드와 ZIP 무결성 검증을 통과했습니다. 실물 COM 및 실제 Telegram 봇 연동은 미검증입니다.
