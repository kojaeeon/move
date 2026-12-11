# PicoLink 0.5.2 · Windows x64

ZIP의 `pico-link.exe`로 기존 파일을 교체한 뒤 대시보드 AI Chat 연결 설정에서 이 실행 파일을 지정합니다.

2만 자 질문에는 아래 세 부분이 모두 필요합니다.
1. 새 대시보드 포터블 또는 최신 dashboard main.
2. 이 PicoLink Windows x64 ZIP.
3. [kja_pi 업데이트](https://github.com/kojaeeon/kja_pi/commit/eaa0c6f77f99a6a990c8c5d84c9b840a5b5315f6): Pi에서 최신 소스를 받은 뒤 `pico-outbox.py serve --ai` 서비스만 재시작하고, Pico의 CIRCUITPY에서는 기존 파일을 백업한 뒤 최신 `firmware/pico/usb_outbox.py`만 교체하고 USB를 다시 연결합니다. Pi OS 재부팅이나 UF2를 다시 설치할 필요는 없습니다.

대화 맥락 최대 1,000,000바이트, 이미지 한 장 최대 5 MiB는 그대로입니다. 실제 Pi/Pico/COM 및 OpenRouter 대신 모의 전송으로 경계를 검사했습니다.

[Windows 소스](https://github.com/kojaeeon/rust_toy/commit/095eb858735e359877660fd572a0bbaf4e267cdf)
