#!/usr/bin/env python3
"""Pilih kota/kabupaten untuk jadwal salat, lalu tulis ke config.json tema (di luar repo).

Pakai: python3 tools/pilih-kota.py [nama kota]   -> membuat backup/theme/
Lalu:  TV_HOST=<ip> tools/theme.sh backup/theme
"""
import json
import os
import shutil
import sys
import urllib.parse
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def cari(nama):
    url = "https://api.myquran.com/v2/sholat/kota/cari/" + urllib.parse.quote(nama)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "cleartv"}), timeout=30) as r:
        return json.load(r).get("data") or []


def main():
    nama = " ".join(sys.argv[1:])
    while True:
        nama = nama or input("Nama kota/kabupaten: ").strip()
        hasil = cari(nama) if nama else []
        if hasil:
            break
        print("Tidak ditemukan, coba nama lain.")
        nama = ""
    for n, k in enumerate(hasil, 1):
        print("%2d. %s" % (n, k["lokasi"]))
    pilihan = ""
    while not (pilihan.isdigit() and 1 <= int(pilihan) <= len(hasil)):
        pilihan = input("Nomor pilihan: ").strip()
    kota = hasil[int(pilihan) - 1]

    tema = os.path.join(ROOT, "backup", "theme")
    path = os.path.join(tema, "config.json")
    if not os.path.exists(path):
        shutil.copytree(os.path.join(ROOT, "themes", "indonesia"), tema, dirs_exist_ok=True)
    with open(path, encoding="utf-8") as f:
        config = json.load(f)
    config["prayer_zone"] = kota["id"]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)
    print("Jadwal diset ke %s. Pastikan zona waktu TV sesuai (WIB/WITA/WIT)." % kota["lokasi"])


if __name__ == "__main__":
    main()
