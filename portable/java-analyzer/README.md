# Java Analyzer v0.3.24 (Windows x64)

이 ZIP은 l0ng-ai/java-analyzer의 공식 Windows x64 ZIP 원본입니다. ZIP 해시와 EXE의 x64 형식을 검증했습니다.

1. ZIP을 풀어 java-analyzer.exe를 원하는 폴더에 둡니다. 설치 프로그램과 관리자 권한은 필요 없습니다.
2. OpenIDEA의 Settings → Languages & Frameworks → Language Servers → java-analyzer → Executable → Path에서 EXE의 전체 경로를 지정합니다.
3. 해당 Java 프로젝트에서 java-analyzer를 활성화하고 Java 파일의 상태가 Running인지 확인합니다. 같은 모듈을 jdtls가 계속 담당하면 디버깅에 기존 java-debug가 쓰일 수 있습니다. 새 어댑터를 시험할 때만 해당 워크스페이스에서 jdtls를 끈 뒤 다시 연결하고, 기존 설정으로 돌아가려면 jdtls를 켭니다.
4. 기존 WildFly 디버그 세션은 Disconnect로 끊고 같은 호스트와 포트로 다시 연결합니다. 배포 JAR이나 WildFly 설정은 변경하지 않습니다.

공식 바이너리 및 소스: https://github.com/l0ng-ai/java-analyzer/releases/tag/v0.3.24
라이선스: upstream Rust workspace는 MIT OR Apache-2.0을 선언합니다. Apache-2.0 사본을 동봉합니다.
