"""Generate one printable QR PNG per bin: python scripts/generate_qr.py"""
import os
import sqlite3
import sys
from pathlib import Path

import qrcode

base = os.environ.get("BASE_URL", "http://localhost:5000").rstrip("/")
dbfile = os.environ.get("DATABASE_URL", "smartsort.db")
out = Path(sys.argv[1] if len(sys.argv) > 1 else "qr_codes")
out.mkdir(exist_ok=True)

for (code,) in sqlite3.connect(dbfile).execute("SELECT code FROM bins"):
    qrcode.make(f"{base}/bin/{code}").save(out / f"{code}.png")
    print("wrote", out / f"{code}.png")
