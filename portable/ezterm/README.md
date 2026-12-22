# ezTerm portable (Windows x64)

Extract ezTerm-portable-windows-x64.zip, then run ezterm.exe with the helix folder beside it.
Press Ctrl+Shift+E in an SSH, CMD or PowerShell tab to open the ezedit command prompt.
SFTP: right-click a file and choose ezedit to open it in the connected SSH tab.
SSH terminal: run from an idle shell prompt; pwd prefills the remote folder before you append a file name.
If UTF-8 decoding fails, confirm ISO-8859-1 in the ezedit prompt to open and save in that encoding.
Local files: right-click a 7z, ZIP, JAR, WAR or EAR file and choose 압축 풀기… to pick the destination.
Local files and SFTP: modification times highlight recently changed files, and known file extensions are color-coded.
Scripts: in Edit script or New script, drag the bottom-right corner of Command to resize it vertically.
Local files and SSH SFTP: right-click a regular file and choose 파일 복제… to create a copy in the same folder without overwriting.
SSH SFTP: select files and press Ctrl+C, then open the destination folder on the same connection and press Ctrl+V. Name conflicts can be skipped or renamed without overwriting.
Local files: select regular files, then Ctrl+C and Ctrl+V in another local folder. Name conflicts can be skipped or renamed; Windows Explorer clipboard has its own menu.
Local files and connected SSH SFTP: drag regular files between the panes to upload or download. Existing names are skipped, not overwritten.
Local files: right-click and choose ezedit로 열기 to open Helix in the right work area; use :wq to save and return.
Settings → 키맵: Ctrl+Shift+L toggles Local files. AI Chat and Scripts menu keys are individually assignable (suggested Ctrl+Shift+A / Ctrl+Shift+S); they start unassigned. Colliding script keys are rejected.
AI Chat: explicitly attach selected SSH, CMD or PowerShell text; supported read-only code actions require user review.
File comparison: choose 비교 기준으로 지정 on a local file, then 기준 파일과 비교 on an SSH SFTP file. The right work area displays a read-only Rust similar diff.
Microsoft Edge WebView2 Runtime must be available on the PC.
This EXE-only build does not include the optional VcXsrv distribution.

Source commit: 9a8652a0cdc568485a4ccb6e25f3b7b3091a86f5
Build: https://github.com/kojaeeon/ezTerm/actions/runs/51016290521
