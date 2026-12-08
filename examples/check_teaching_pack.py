#!/usr/bin/env python3
"""Check the Parle teaching-pack ZIP against its internal CSV without extracting."""

import argparse
import csv
import hashlib
import io
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile


def sha256_stream(stream):
    digest = hashlib.sha256()
    for block in iter(lambda: stream.read(65536), b""):
        digest.update(block)
    return digest.hexdigest()


def check_pack(path):
    with path.open("rb") as file:
        archive_hash = sha256_stream(file)
    with ZipFile(path) as archive:
        members = [member for member in archive.infolist() if not member.is_dir()]
        by_name = {member.filename: member for member in members}
        if len(by_name) != len(members):
            raise ValueError("ZIP contains duplicate file names")
        with archive.open("MANIFEST.csv") as manifest:
            rows = list(csv.DictReader(io.TextIOWrapper(manifest, encoding="utf-8")))
        listed = {row["path"] for row in rows}
        if len(listed) != len(rows):
            raise ValueError("manifest contains duplicate file names")
        if listed != by_name.keys() - {"MANIFEST.csv"}:
            raise ValueError("manifest and ZIP file list differ")
        for row in rows:
            name = row["path"]
            member = by_name[name]
            if member.file_size != int(row["bytes"]):
                raise ValueError(f"wrong file size: {name}")
            with archive.open(member) as payload:
                if sha256_stream(payload) != row["sha256"]:
                    raise ValueError(f"SHA-256 mismatch: {name}")
        audio_files = sum(name.startswith("audio/phonemes/") and name.endswith(".m4a") for name in listed)
    return archive_hash, len(rows), audio_files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_file", type=Path)
    args = parser.parse_args()
    try:
        archive_hash, payloads, audio_files = check_pack(args.zip_file)
    except (OSError, BadZipFile, KeyError, ValueError, RuntimeError) as error:
        print(f"Check failed: {error}", file=sys.stderr)
        return 1
    print(f"Archive SHA-256: {archive_hash}")
    print(f"Verified payloads: {payloads} ({audio_files} M4A sound references)")
    print("Read LICENSE.txt in the ZIP to determine what you can reuse.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
