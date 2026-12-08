# Hotkeys 0.1.7 · Windows x64 portable

Extract hotkeys-windows-x64-portable.zip. Run without arguments for the tray.

The new `clipboard` action copies text without typing or pasting. Press Ctrl+V yourself.

One-shot commands:
hotkeys.exe run notify --title "Done" --msg "Completed"
hotkeys.exe run url --url "http://localhost:8080/health"
hotkeys.exe run exe --path "C:\tools\tool.exe" -- --config "C:\work\config.toml"

URL dispatch returns immediately. The silent worker has a five-second total deadline.
See the README inside the ZIP for Korean instructions and legacy notification syntax.

Source commit: 2f0a4cd77bd1c95842b98e74562c532e744bead8
Build: https://github.com/kojaeeon/move/actions/runs/47991025047
