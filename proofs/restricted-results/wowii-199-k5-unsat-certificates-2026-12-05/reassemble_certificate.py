#!/usr/bin/env python3
"""Reassemble and verify the canonical certificate JSON from transport parts."""

from __future__ import annotations

import hashlib
from pathlib import Path


EXPECTED_BYTES = 5_209_492
EXPECTED_SHA256 = "cfe35955cd278cfe70d554db4002872935eb28a07d25bb3a4b535162b1c4c8dd"


def main() -> None:
    parts = sorted(Path("certificate_parts").glob("part-*.txt"))
    assert parts
    raw = b"".join(p.read_bytes() for p in parts)
    assert len(raw) == EXPECTED_BYTES
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    Path("cycle292_unsat_certificates.json").write_bytes(raw)
    print({"parts": len(parts), "bytes": len(raw), "sha256": EXPECTED_SHA256})


if __name__ == "__main__":
    main()
