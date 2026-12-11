# PicoLink 0.5.3 · Windows x64

[포터블 ZIP](pico-link-0.5.3-windows-x64.zip?raw=1) · [SHA-256](pico-link-0.5.3-windows-x64.zip.sha256)

Windows ↔ Pi 파일 전송과 Pi 웹 Outbox 등록이 파일당 **200 MB (200,000,000바이트)**까지 가능합니다. 웹에서는 공개 HTTP(S) 직접 다운로드 주소를 받습니다. 로그인 필요 링크와 내부망 주소는 지원하지 않습니다.

1. Windows에서 ZIP을 풀고 `pico-link.exe`를 교체합니다. 경로를 바꿨다면 대시보드 AI Chat 설정의 EXE 경로도 갱신합니다.
2. Pi에서 소스를 업데이트하고 기존 웹 앱과 `pico-outbox.py serve`를 같은 옵션으로 재시작합니다.
3. 속도 개선이 적용된 Pico에서는 CIRCUITPY의 `usb_outbox.py`를 백업·교체하고 USB를 다시 연결합니다. 그 전 펌웨어라면 안내의 세 파일을 함께 교체합니다.

[Pi와 Pico 설치 안내](https://github.com/kojaeeon/kja_pi/blob/4011a82e8cda7f36baa478e27a3e807254344265/docs/pico-firmware.md#파일당-200-mb로-업데이트-picolink-053) · [Windows 소스](https://github.com/kojaeeon/rust_toy/commit/69040933200e2a3c4230a586653dd03bff908627)

대시보드 재설치, Pi OS 재부팅, UF2 재설치는 필요 없습니다. AI Chat 2만 자, 대화 맥락 1,000,000바이트, 이미지 5 MiB 제한은 유지됩니다. 이어받기는 지원하지 않습니다. 실제 COM 장비 대신 자동화 테스트로 200 MB와 한도 초과를 검증했습니다.
