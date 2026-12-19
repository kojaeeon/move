# PicoLink Windows x64 포터블

- [0.6.4 ZIP](pico-link-0.6.4-windows-x64.zip?raw=1) · [SHA-256](pico-link-0.6.4-windows-x64.zip.sha256): 64 KiB 규격의 Pico 펌웨어·Pi 서비스용.
- [0.6.3 ZIP](pico-link-0.6.3-windows-x64.zip?raw=1): 기존 4 KiB 규격 장치용.

0.6.4는 PC→Pi 파일 송신과 PL4 AI 요청의 ACK 간격을 64 KiB로 맞춥니다.
Pi→PC 수신과 파일당 200 MB 제한, 텔레그램 기능은 그대로입니다.
Windows 테스트와 EXE 실행 확인 완료. 실물 COM 속도는 미측정입니다.

Source commit: fff5a2ba08c681f5620badba73a13ce91456e74f
