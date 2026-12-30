# Portable downloads

## pico-link 0.6.3 · Windows x64

Pico USB COM을 통한 양방향 파일 전송, Dashboard AI Chat과 Work 텔레그램 대화를 지원합니다.

- [포터블 ZIP 다운로드](portable/pico-link/pico-link-0.6.3-windows-x64.zip?raw=1)
- [ZIP 체크섬](portable/pico-link/pico-link-0.6.3-windows-x64.zip.sha256)
- [Windows 사용법](https://github.com/kojaeeon/rust_toy/tree/main/pico-link)
- [Pi와 Pico 설정 안내](portable/pico-link/README.md)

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

## OpenIDEA 0.1.64 — Windows x64

아래 분할 파일 3개, SHA-256 파일, 합치기 스크립트를 한 폴더에 저장하세요.
그 폴더에서 PowerShell을 열고 `./Join-OpenIDEA.ps1`을 실행하면 체크섬을 확인한 뒤 원본 ZIP이 만들어집니다.
이후 생성된 ZIP을 압축 해제하세요.

- [분할 파일 1/3](portable/openidea/OpenIDEA_0.1.64_windows_x64_portable.zip.001?raw=1)
- [분할 파일 2/3](portable/openidea/OpenIDEA_0.1.64_windows_x64_portable.zip.002?raw=1)
- [분할 파일 3/3](portable/openidea/OpenIDEA_0.1.64_windows_x64_portable.zip.003?raw=1)
- [Windows 합치기 스크립트](portable/openidea/Join-OpenIDEA.ps1?raw=1)
- [SHA-256](portable/openidea/OpenIDEA_0.1.64_windows_x64_portable.zip.sha256?raw=1)
- [공식 릴리스](https://github.com/l0ng-ai/openidea/releases/tag/v0.1.64)

## Logwatch 0.1.4 — Linux x64

Linux x86-64용 정적 실행 파일입니다. 압축을 푼 폴더에서
`./logwatch /path/to/application.log`로 실행하세요.

- [포터블 TAR.GZ 다운로드](portable/logwatch/logwatch-0.1.4-linux-x64-portable.tar.gz?raw=1)
- [SHA-256](portable/logwatch/logwatch-0.1.4-linux-x64-portable.tar.gz.sha256)
- [소스 커밋](https://github.com/kojaeeon/rust_toy/commit/ee205d7a2847a4b4ff580c5f7cd40e9303003a6e)
