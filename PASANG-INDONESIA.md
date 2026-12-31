# Pasang di Indonesia (jadwal Kemenag)

Fork ini mengambil jadwal salat dari api.myquran.com, bukan JAKIM. Pemeriksaan model TV, cadangan, dan
debloat tetap mengikuti [AGENTS.md](AGENTS.md) langkah 1-3. Jangan pakai `dist/clear-tv-islamic.apk` (versi JAKIM).

1. Aktifkan USB debugging di TV, catat IP-nya.
2. `python3 -m venv tools/venv && tools/venv/bin/pip install -r tools/requirements.txt`
3. `TV_HOST=<ip> APK=dist/clear-tv-indonesia.apk launcher/build-and-install.sh`
4. `python3 tools/pilih-kota.py` lalu pilih kota/kabupaten.
5. `TV_HOST=<ip> tools/theme.sh backup/theme`
6. `TV_HOST=<ip> tools/venv/bin/python -I tools/tv.py 'settings put secure screensaver_components com.gathin.tvhome/.ClockDream'`

Ganti kota: ulangi langkah 4 dan 5, lalu tekan Home. Zona waktu TV harus sesuai kota (WIB/WITA/WIT).
Untuk agen AI: tanyakan kota pengguna; jangan menebak.
