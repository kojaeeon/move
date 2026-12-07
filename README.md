# Portable downloads

## pico-link 0.4.0 · Windows x64

Windows에서 직접 고른 승인 파일 하나를 Pi의 inbox로 보낼 수 있습니다. 기존 Pi → Windows 수신은 유지하고, 역방향은 Pi에서 `--inbox`를 지정해야 켜집니다.

- [포터블 ZIP 다운로드](portable/pico-link/pico-link-0.4.0-windows-x64.zip?raw=1)
- [ZIP 체크섬](portable/pico-link/pico-link-0.4.0-windows-x64.zip.sha256)
- [Pi와 Pico 업데이트 안내](https://github.com/kojaeeon/kja_pi/blob/main/docs/pico-firmware.md#windows에서-pi-inbox로-보내기-pico-link-040)

## pico-link 0.3.1 · Windows x64

Pi 웹 등록과 USB 수신 한도를 파일당 99 MB(99,000,000바이트)로 높였습니다. 최신 Pi 앱과 Pico의 `usb_outbox.py`가 필요합니다.

- [포터블 ZIP 다운로드](portable/pico-link/pico-link-0.3.1-windows-x64.zip?raw=1)
- [ZIP 체크섬](portable/pico-link/pico-link-0.3.1-windows-x64.zip.sha256)
- [Windows 사용법](https://github.com/kojaeeon/rust_toy/tree/main/pico-link)
- [Pi와 Pico 업데이트 안내](https://github.com/kojaeeon/kja_pi/blob/main/docs/pico-firmware.md#pi에서-등록한-파일-받기-pico-link-031)

## pico-link 0.3.0 · Windows x64

라즈베리파이의 등록 파일을 Pico USB 데이터 COM으로 받는 시험판입니다. 파일 목록 및 ID 선택, 시작·종료 시각, 진행률·수신 속도를 표시합니다. 파일당 1 MiB까지 받으며 SHA 입력 없이 크기와 CRC32를 확인합니다.

- [포터블 ZIP 다운로드](portable/pico-link/pico-link-0.3.0-windows-x64.zip?raw=1)
- [ZIP 체크섬](portable/pico-link/pico-link-0.3.0-windows-x64.zip.sha256)
- [Windows 사용법](https://github.com/kojaeeon/rust_toy/tree/main/pico-link)
- [Pi와 Pico 설치 안내](https://github.com/kojaeeon/kja_pi/blob/main/docs/pico-firmware.md#pi에서-등록한-파일-받기-pico-link-030)

## pico-link 0.2.0 · Windows x64

Pico USB 시리얼 포트 목록과 PING/PONG 확인용 도구입니다. 업데이트된 Pico 펌웨어에서 승인된 파일 하나를 최대 1KB까지 받을 수 있습니다.

- [포터블 ZIP 다운로드](portable/pico-link/pico-link-0.2.0-windows-x64.zip?raw=1)
- [SHA-256](portable/pico-link/pico-link-0.2.0-windows-x64.zip.sha256)
- [사용법](https://github.com/kojaeeon/rust_toy/tree/main/pico-link)

## kfind 0.2.1 — Windows x64

Toy Everything의 새 이름입니다. 일반 PowerShell에서 `--index-folder`로 색인한 뒤 `kfind.exe`를 실행해 검색하세요. `where` CLI 검색도 지원하며, NTFS 직접 색인(`--index-ntfs`)만 관리자 권한이 필요합니다. EXE 옆 `kfind.toml`에서 색인·표시 제외 경로를 따로 지정할 수 있습니다.

- [포터블 ZIP 다운로드](portable/kfind/kfind-0.2.1-windows-x64-portable.zip?raw=1)
- [SHA-256](portable/kfind/kfind-0.2.1-windows-x64-portable.zip.sha256)
- [한글 사용 설명서](portable/kfind/README.md)
- [소스 커밋](https://github.com/kojaeeon/rust_toy/commit/d81e5f4795473888bd6aaa1a132bafdaf2d73bce)
- [이전 kfind 0.2.0](portable/kfind/kfind-0.2.0-windows-x64-portable.zip?raw=1)
- [이전 Toy Everything 0.1.1](portable/everything/README.md)

## Logwatch 0.1.4 — Windows x64

Java·SQL·XML 로그를 실시간으로 보는 터미널 프로그램입니다. ZIP을 압축 해제하고 해당 폴더에서 PowerShell 또는 ezTerm을 열어 실행하세요.

~~~powershell
.\logwatch.exe
.\logwatch.exe 'C:\server\logs\application.log'
.\logwatch.exe --dump
~~~

- [포터블 ZIP 다운로드](portable/logwatch/logwatch-0.1.4-windows-x64-portable.zip?raw=1)
- [SHA-256](portable/logwatch/logwatch-0.1.4-windows-x64-portable.zip.sha256)
- [소스 커밋](https://github.com/kojaeeon/rust_toy/commit/5927cb54fa6f79069e90ae37916472058d9918ca)

## OpenIDEA 0.1.58 — Windows x64

아래 분할 파일 2개, SHA-256 파일, 합치기 스크립트를 한 폴더에 저장하세요.
그 폴더에서 PowerShell을 열고 `./Join-OpenIDEA.ps1`을 실행하면 체크섬을 확인한 뒤 원본 ZIP이 만들어집니다.
이후 생성된 ZIP을 압축 해제하세요.

- [분할 파일 1/2](portable/openidea/OpenIDEA_0.1.58_windows_x64_portable.zip.001?raw=1)
- [분할 파일 2/2](portable/openidea/OpenIDEA_0.1.58_windows_x64_portable.zip.002?raw=1)
- [Windows 합치기 스크립트](portable/openidea/Join-OpenIDEA.ps1?raw=1)
- [SHA-256](portable/openidea/OpenIDEA_0.1.58_windows_x64_portable.zip.sha256?raw=1)
- [공식 릴리스](https://github.com/l0ng-ai/openidea/releases/tag/v0.1.58)

## Logwatch 0.1.4 — Linux x64

Linux x86-64용 정적 실행 파일입니다. 압축을 푼 폴더에서
`./logwatch /path/to/application.log`로 실행하세요.

- [포터블 TAR.GZ 다운로드](portable/logwatch/logwatch-0.1.4-linux-x64-portable.tar.gz?raw=1)
- [SHA-256](portable/logwatch/logwatch-0.1.4-linux-x64-portable.tar.gz.sha256)
- [소스 커밋](https://github.com/kojaeeon/rust_toy/commit/ee205d7a2847a4b4ff580c5f7cd40e9303003a6e)
