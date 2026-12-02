# Hotkeys 0.1.6 · Windows x64 portable

Extract hotkeys-windows-x64-portable.zip. Run without arguments for the tray.

One-shot commands:
hotkeys.exe run notify --title "Done" --msg "Completed"
hotkeys.exe run url --url "http://localhost:8080/health"
hotkeys.exe run exe --path "C:\tools\tool.exe" -- --config "C:\work\config.toml"

URL dispatch returns immediately. The silent worker has a five-second total deadline.
See the README inside the ZIP for Korean instructions and legacy notification syntax.

Source commit: 7cd900e9c3e39f7211a7cc96ab22884d665bca39
Build: https://github.com/kojaeeon/move/actions/runs/46992600295
