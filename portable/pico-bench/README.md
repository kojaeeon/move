[Windows x64 포터블 ZIP](pico-bench-0.1.0-windows-x64.zip) · [SHA-256](pico-bench-0.1.0-windows-x64.zip.sha256)

# Pico Bench 0.1.0

PicoLink 파일 전송을 따로 재는 Windows x64 포터블 CLI입니다. 기존 PicoLink 실행 파일, 대시보드, Pico 펌웨어, Pi 서버는 변경하지 않습니다. 기존 PL3 파일 전송이 되는 승인된 장비에서만 실행하세요. 인터넷/API는 사용하지 않습니다.

## 빠르게 시작 (Windows → Pi)

1. ZIP을 쓰기 가능한 폴더에 풀고 해당 폴더에서 PowerShell 또는 cmd를 엽니다.
2. 같은 포트를 쓰는 AI Chat/전송 작업을 끝낸 뒤 아래를 실행합니다. COM4는 데이터 포트에 맞게 바꾸세요. 기존 Pi Inbox가 활성화되어 있어야 합니다.
3. 안내에 `YES`를 입력합니다. PC의 실제 파일은 읽거나 보내지 않고 프로그램이 만든 5 MiB 합성 데이터만 보냅니다.

```powershell
.\pico-bench.exe send COM4 5 3
```

마지막 숫자는 반복 횟수(1~5, 생략 시 3)입니다. 5 대신 50도 가능합니다. Pi Inbox에 각 시험의 `pico-bench-…bin` 파일이 남으니 필요 없으면 기존 파일전송 화면에서 해당 테스트 파일만 정리하세요.

## 반대 방향 (Pi → Windows)

동봉된 `pico-bench-fixture.py`를 승인된 방법으로 Pi에 옮깁니다. 다음은 **Pi**에서 `kja_pi` 저장소 루트 기준입니다. 이미 같은 이름으로 만들어 등록했다면 기존 파일/ID를 재사용하세요. 생성기는 기존 파일을 덮어쓰지 않습니다.

```sh
python3 /경로/pico-bench-fixture.py 5
python3 tools/pico-outbox.py add ./pico-bench-5MiB.bin
```

그런 다음 **Windows**에서:

```powershell
.\pico-bench.exe list COM4
.\pico-bench.exe receive COM4 F0123456789AB 3
```

예시의 ID는 목록에 나온 실제 ID로 바꾸세요. 이름·크기·CRC가 벤치마크용 데이터와 일치하는 항목만 표시하고 받습니다. 실측에는 실제 파일 저장과 CRC 검증이 포함됩니다. Windows 수신 사본은 이번 실행 전용 임시 폴더에 두고 정상 종료 시 정리됩니다. Pi Outbox 원본과 등록은 건드리지 않습니다.

이미 만들어 둔 안전한 전송 경로로 파일을 등록할 때는 Windows에서 `.\pico-bench.exe fixture 5`로 같은 파일을 만드는 방법도 있습니다.

## 숫자 읽기

- **본문 KiB/s**: READY/BEGIN 이후부터 마지막 본문까지. Windows→Pi의 블록별 ACK 대기는 포함됩니다.
- **저장 확인 초**: GET/PUT 요청을 보내기 직전부터 CRC·저장 확인까지. 포트 열기, 파일 목록, 테스트 데이터 생성, 사용자 확인 시간은 제외합니다.
- 콘솔에는 회차별 결과와 중앙값, CSV에는 성공한 회차별 방향·포트·크기·본문 시간·저장 시간·처리율이 남습니다. 중간 실패 시 중단하고 이전에 저장한 성공 행은 유지합니다.
- 동일한 COM 포트, Wi-Fi, 크기, 반복 횟수로 개선 전후를 비교하세요. 이 도구가 재는 것은 **Windows↔Pico↔Pi 전체 전송**입니다. USB 단독이나 Wi-Fi 단독 속도는 아닙니다.
- AI Chat이나 기존 PicoLink가 동시에 COM 포트를 사용 중이면 먼저 끝내세요.
- 실제 Windows/Pico/Pi 조합에서의 성능은 현장 실행으로 확인해야 합니다. ZIP에는 소스도 포함했습니다.
