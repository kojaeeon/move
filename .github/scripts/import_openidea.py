"""Mirror the official Windows x64 portable as one ZIP or fixed-size ZIP parts."""
import hashlib
import json
import os
import re
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path

UPSTREAM = "l0ng-ai/openidea"
CHUNK = 1024 * 1024
PART_SIZE = 64 * CHUNK
GIT_LIMIT = 100 * CHUNK
MAX_SIZE = 1024 * CHUNK
PORTABLE_FILE = re.compile(
    r"OpenIDEA_(\d+\.\d+\.\d+)_windows_x64_portable\.zip(?:\.sha256|\.\d{3})?"
)


def hash_files(paths):
    digest = hashlib.sha256()
    for path in paths:
        with path.open("rb") as stream:
            while chunk := stream.read(CHUNK):
                digest.update(chunk)
    return digest.hexdigest()


def part_names(name, size):
    if size < GIT_LIMIT:
        return [name]
    return [f"{name}.{i:03d}" for i in range(1, (size + PART_SIZE - 1) // PART_SIZE + 1)]


def stage_release(downloaded, stage, names, size, expected):
    if downloaded.stat().st_size != size or hash_files([downloaded]) != expected:
        raise ValueError("Official portable checksum or size mismatch")
    with zipfile.ZipFile(downloaded) as archive:
        if archive.testzip() is not None:
            raise ValueError("Corrupt ZIP")
        if not any(Path(p).name.lower() == "openidea.exe" for p in archive.namelist()):
            raise ValueError("OpenIDEA executable missing")
    if len(names) == 1:
        shutil.copyfile(downloaded, stage / names[0])
    else:
        with downloaded.open("rb") as source:
            for name in names:
                with (stage / name).open("wb") as output:
                    remaining = PART_SIZE
                    while remaining and (chunk := source.read(min(CHUNK, remaining))):
                        output.write(chunk)
                        remaining -= len(chunk)
    paths = [stage / name for name in names]
    if any(p.stat().st_size >= GIT_LIMIT for p in paths) or hash_files(paths) != expected:
        raise ValueError("Split output does not match the official portable ZIP")
    return paths


def update_readme(readme, version, tag, names, archive):
    section = [f"## OpenIDEA {version} — Windows x64", ""]
    if len(names) == 1:
        section += [
            "ZIP을 압축 해제한 뒤 OpenIDEA 실행 파일을 실행하세요.", "",
            f"- [포터블 ZIP 다운로드](portable/openidea/{archive}?raw=1)",
        ]
    else:
        section += [
            f"아래 분할 파일 {len(names)}개, SHA-256 파일, 합치기 스크립트를 한 폴더에 저장하세요.",
            "그 폴더에서 PowerShell을 열고 `./Join-OpenIDEA.ps1`을 실행하면 체크섬을 확인한 뒤 원본 ZIP이 만들어집니다.",
            "이후 생성된 ZIP을 압축 해제하세요.", "",
        ]
        section.extend(f"- [분할 파일 {i}/{len(names)}](portable/openidea/{name}?raw=1)"
                       for i, name in enumerate(names, 1))
        section.append("- [Windows 합치기 스크립트](portable/openidea/Join-OpenIDEA.ps1?raw=1)")
    section += [
        f"- [SHA-256](portable/openidea/{archive}.sha256?raw=1)",
        f"- [공식 릴리스](https://github.com/{UPSTREAM}/releases/tag/{tag})",
    ]
    text = readme.read_text(encoding="utf-8")
    replacement = "\n".join(section) + "\n"
    pattern = r"(?ms)^## OpenIDEA [^\n]*— Windows x64\n.*?(?=^## |\Z)"
    if re.search(pattern, text):
        text = re.sub(pattern, lambda _: replacement + "\n", text, count=1)
    else:
        text = text.rstrip() + "\n\n" + replacement
    readme.write_text(text, encoding="utf-8")


def import_release(release, root=Path(".")):
    tag = release["tag_name"]
    if release.get("draft") or release.get("prerelease"):
        raise ValueError("Expected a published stable release")
    if not re.fullmatch(r"v?\d+\.\d+\.\d+", tag):
        raise ValueError(f"Unsupported release tag: {tag!r}")
    version = tag.removeprefix("v")
    archive = f"OpenIDEA_{version}_windows_x64_portable.zip"
    assets = [item for item in release["assets"] if item["name"] == archive]
    if len(assets) != 1:
        raise ValueError(f"Official Windows x64 portable not available: {archive}")
    asset = assets[0]
    digest, size = asset.get("digest") or "", asset["size"]
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ValueError("Official SHA-256 digest unavailable; preserving existing files")
    if not 0 < size <= MAX_SIZE:
        raise ValueError("Unsupported asset size; preserving existing files")
    expected = digest.split(":", 1)[1]
    names = part_names(archive, size)
    destination = root / "portable/openidea"
    destination.mkdir(parents=True, exist_ok=True)
    if len(names) > 1 and not (destination / "Join-OpenIDEA.ps1").is_file():
        raise ValueError("Missing PowerShell join script")
    files = [destination / name for name in names]
    checksum = f"{archive}.sha256"
    if not (all(p.is_file() and 0 < p.stat().st_size < GIT_LIMIT for p in files)
            and sum(p.stat().st_size for p in files) == size and hash_files(files) == expected):
        url = f"https://github.com/{UPSTREAM}/releases/download/{tag}/{archive}"
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            downloaded = base / archive
            stage = base / "verified"
            stage.mkdir()
            read = 0
            with urllib.request.urlopen(url, timeout=120) as source, downloaded.open("wb") as output:
                while chunk := source.read(CHUNK):
                    read += len(chunk)
                    if read > size:
                        raise ValueError("Download exceeds the official file size")
                    output.write(chunk)
            paths = stage_release(downloaded, stage, names, size, expected)
            for path in paths:
                shutil.copyfile(path, destination / path.name)
        print(f"Imported {tag} ({len(names)} file(s))")
    else:
        print(f"{tag} already verified; download skipped")

    (destination / checksum).write_text(f"{expected}  {archive}\n", encoding="utf-8")
    update_readme(root / "README.md", version, tag, names, archive)
    # Only clean older OpenIDEA Windows x64 files after verifying the replacement.
    latest = tuple(map(int, version.split(".")))
    keep = {*names, checksum}
    for previous in destination.iterdir():
        match = PORTABLE_FILE.fullmatch(previous.name)
        if match and previous.is_file() and previous.name not in keep:
            if tuple(map(int, match[1].split("."))) <= latest:
                previous.unlink()
                print(f"Removed old portable: {previous.name}")
    return version


def main():
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token := os.getenv("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"https://api.github.com/repos/{UPSTREAM}/releases/latest", headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        version = import_release(json.load(response))
    if env := os.getenv("GITHUB_ENV"):
        with open(env, "a", encoding="utf-8") as output:
            output.write(f"OPENIDEA_VERSION={version}\n")


if __name__ == "__main__":
    main()
