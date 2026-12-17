"""Receive one existing PicoLink PL3 Outbox file using Python 3 + pyserial.

Example: py receive_pico_file.py COM4 F0123456789AB -o test.bin
"""
import argparse
import os
from pathlib import Path
import re
import sys
import tempfile
import zlib


ID = re.compile(r"F[0-9A-F]{12}")
ITEM = re.compile(rb"ITEM (F[0-9A-F]{12}) ((?:0|[1-9][0-9]{0,8})) ([0-9a-f]{8}) [^ ]+ (.+)")
MAX_SIZE = 200_000_000


def read_line(port):
    line = port.read_until(b"\n", 1024)
    if not line.endswith(b"\n"):
        raise ValueError("Incomplete or oversized PL3 response")
    return line[:-1]


def request(port, command):
    data = (command + "\n").encode("ascii")
    if port.write(data) != len(data):
        raise OSError("Incomplete PL3 request")


def find_item(port, file_id):
    request(port, "PL3 FILES")
    selected = None
    for _ in range(65):
        line = read_line(port)
        if line == b"END":
            if selected is None:
                raise ValueError(f"Outbox ID not found: {file_id}")
            return selected
        match = ITEM.fullmatch(line)
        if match is None:
            raise ValueError(f"Unexpected PL3 response: {line!r}")
        ident, size, crc, name = match.groups()
        if ident.decode("ascii") == file_id:
            if selected is not None:
                raise ValueError(f"Duplicate Outbox ID: {file_id}")
            selected = int(size), crc.decode("ascii"), name.decode("utf-8")
    raise ValueError("Outbox list exceeds 64 entries or has no footer")


def receive(port, file_id, size, expected_crc, destination):
    if not ID.fullmatch(file_id) or not 0 <= size <= MAX_SIZE:
        raise ValueError("Invalid file ID or size")
    if not re.fullmatch(r"[0-9a-f]{8}", expected_crc):
        raise ValueError("Invalid CRC32")
    if os.path.lexists(destination):
        raise FileExistsError(destination)

    temp = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=destination.parent, prefix=".pico-", suffix=".part", delete=False
        ) as out:
            temp = Path(out.name)
            request(port, f"PL3 GET {file_id} {size} {expected_crc}")
            header = read_line(port)
            if header != f"BEGIN {size} {expected_crc}".encode("ascii"):
                raise ValueError(f"Unexpected PL3 response: {header!r}")
            remaining, crc = size, 0
            while remaining:
                chunk = port.read(min(remaining, 16384))
                if not chunk:
                    raise TimeoutError("File stream interrupted")
                out.write(chunk)
                crc = zlib.crc32(chunk, crc)
                remaining -= len(chunk)
            if read_line(port) != b"END":
                raise ValueError("Missing PL3 footer")
            if f"{crc:08x}" != expected_crc:
                raise ValueError("CRC32 mismatch")
        if os.name == "nt":
            # On Windows rename fails if the destination already exists.
            os.rename(temp, destination)
            temp = None
        else:
            # POSIX rename can overwrite. A hard link fails if the name exists.
            os.link(temp, destination)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", help="Pico USB data port, e.g. COM4")
    parser.add_argument("file_id", type=str.upper)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"COM[1-9][0-9]*", args.port.upper()):
        parser.error("Specify a Windows COM port, e.g. COM4")
    if not ID.fullmatch(args.file_id):
        parser.error("Specify the Outbox file ID: F followed by 12 hex digits")
    destination = args.output or Path(f"received-{args.file_id}.bin")
    try:
        import serial
    except ImportError:
        parser.error("pyserial is required")
    try:
        if os.path.lexists(destination):
            raise FileExistsError(destination)
        with serial.Serial(args.port.upper(), 115200, timeout=10, write_timeout=3) as port:
            size, crc, name = find_item(port, args.file_id)
            if size > MAX_SIZE:
                raise ValueError("File too large")
            print(f"{name!r} ({size} bytes) -> {destination}")
            if input("Type YES to receive: ") != "YES":
                return 0
            receive(port, args.file_id, size, crc, destination)
        print(f"Saved: {destination}")
        return 0
    except (OSError, ValueError, EOFError, KeyboardInterrupt) as exc:
        print(f"Receive failed or cancelled: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
