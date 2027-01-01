# Memasang Clear TV Islamic, langkah demi langkah

<p><a href="INSTALL.md">English</a> · <b>Bahasa Indonesia</b> · <a href="../README.md">Kembali ke README</a></p>

Panduan ini untuk siapa saja. Anda tidak perlu bisa coding dan tidak perlu Java atau Android SDK: cukup salin
beberapa perintah dari halaman ini ke komputer. Waktunya kira-kira 30 menit, dan semuanya bisa dibatalkan.

**Yang diperlukan**

- **Android TV atau Google TV**, Android 8 ke atas (Sony, TCL, Sharp, Philips, Xiaomi, Hisense versi Android,
  Chromecast with Google TV, Mi Box...). TV Samsung, LG, dan Roku tidak bisa.
- **Komputer** (Windows atau Mac) yang tersambung ke **Wi-Fi yang sama** dengan TV.
- Opsional: **rekaman azan** favorit Anda dalam bentuk file MP3.

Di perintah berikut, ganti `192.168.1.50` dengan alamat TV Anda (langkah 3). Perintah Mac dan Windows ditulis
terpisah; pakai yang sesuai dengan komputer Anda.

---

## Bagian 1: di TV

### 1. Pastikan TV Anda Android TV

Di TV: **Settings → Device Preferences → About** (di sebagian TV: **Settings → System → About**). Cari **Android
TV OS version**: harus **8 atau lebih**. Kalau tidak ada tulisan "Android TV" sama sekali, TV tersebut tidak bisa
dipasangi, tetapi Google TV stick di port HDMI bisa.

### 2. Nyalakan Developer options dan USB debugging

1. Di **About**, gulir ke bawah sampai ketemu **Build**.
2. Tekan **OK pada Build tujuh kali** sampai muncul *"You are now a developer"*. Kalau diminta PIN, masukkan.
3. Tekan **Back** sekali. Akan ada menu baru, **Developer options**.
4. Buka menu itu dan nyalakan **USB debugging**. Kalau ada **Network debugging** atau **ADB debugging**,
   nyalakan juga.

Tidak perlu kabel; semuanya lewat Wi-Fi.

### 3. Cari alamat IP TV

**Settings → Device Preferences → About → Status → IP address**, atau **Settings → Network & Internet** lalu pilih
Wi-Fi Anda. Catat angka yang bentuknya seperti `192.168.1.50`.

---

## Bagian 2: di komputer

### 4. Pasang Python (sekali saja)

- **Mac:** buka **Terminal** (Cmd + Space, ketik *Terminal*, Enter), lalu ketik `python3 --version`. Kalau muncul
  nomor versi, Python sudah ada. Kalau tidak, pasang dari [python.org/downloads](https://www.python.org/downloads/).
- **Windows:** pasang dari [python.org/downloads](https://www.python.org/downloads/). Di layar pertama installer,
  **centang "Add python.exe to PATH"**.

### 5. Unduh Clear TV Islamic

1. Buka [github.com/fahmi-rnf/cleartv-Islamic](https://github.com/fahmi-rnf/cleartv-Islamic).
2. Klik tombol hijau **Code**, lalu **Download ZIP**.
3. Ekstrak ke folder **Documents**. Hasilnya folder `cleartv-Islamic-main`.

### 6. Buka terminal di folder itu

- **Mac:**
  ```bash
  cd ~/Documents/cleartv-Islamic-main
  ```
- **Windows:** buka folder `cleartv-Islamic-main` di File Explorer, klik bar alamat, ketik `powershell`, tekan
  Enter. Lalu izinkan skrip berjalan di jendela ini:
  ```powershell
  Set-ExecutionPolicy -Scope Process Bypass
  ```

Biarkan jendela ini terbuka sampai selesai.

### 7. Siapkan alat (sekali saja)

- **Mac:**
  ```bash
  python3 -m venv tools/venv && tools/venv/bin/pip install -r tools/requirements.txt
  ```
- **Windows:**
  ```powershell
  py -m venv tools\venv; tools\venv\Scripts\pip install -r tools\requirements.txt
  ```

### 8. Sambungkan ke TV

- **Mac:**
  ```bash
  export TV_HOST=192.168.1.50
  tools/venv/bin/python -I tools/tv.py --probe
  ```
- **Windows:**
  ```powershell
  $env:TV_HOST = "192.168.1.50"
  tools\venv\Scripts\python -I tools\tv.py --probe
  ```

**Lihat TV:** muncul kotak **"Allow USB debugging?"**. Centang **Always allow from this computer**, tekan **OK**,
lalu jalankan perintah kedua sekali lagi.

Berhasil kalau muncul enam baris, dari `ro.product.model = ...` sampai `ro.product.manufacturer = ...`. Kalau
muncul *timeout* atau *connection refused*, USB debugging belum menyala atau alamatnya salah (langkah 2 dan 3).

### 9. Simpan daftar aplikasi TV (untuk berjaga-jaga)

- **Mac:** `tools/venv/bin/python -I tools/tv.py 'pm list packages' > aplikasi-tv-saya.txt`
- **Windows:** `tools\venv\Scripts\python -I tools\tv.py 'pm list packages' > aplikasi-tv-saya.txt`

---

## Bagian 3: pasang Clear TV Islamic

### 10. Pasang dan jadikan layar utama

- **Mac:**
  ```bash
  APK=dist/clear-tv-islamic.apk launcher/build-and-install.sh
  ```
- **Windows:**
  ```powershell
  launcher\build-and-install.ps1 -Apk dist\clear-tv-islamic.apk
  ```

Layar TV akan berganti beberapa kali. Selesai kalau muncul
**`Installed. Press Home on the remote to see it.`** Tekan **Home** di remote. Kalau ada yang gagal, skrip
otomatis mengembalikan layar utama asli dan memberi tahu sebabnya.

### 11. Pilih kota atau kabupaten

- **Mac:** `python3 tools/pilih-kota.py`
- **Windows:** `py tools\pilih-kota.py`

Ketik nama kota atau kabupaten (misalnya `kuningan`), lalu ketik nomor pilihannya. Hasilnya disimpan di folder
`backup/theme`. Pastikan zona waktu TV sesuai (WIB/WITA/WIT).

### 12. Ganti suara azan (opsional)

`backup/theme` sudah berisi `azan.mp3` dan `azan-subuh.mp3` (khusus Subuh). Untuk suara lain, timpa dengan
rekaman Anda sendiri dengan nama yang sama persis.

### 13. Foto masjid

16 foto sudah ada di `backup/theme/masjid`, tidak perlu mengunduh apa pun.

### 14. Kirim tema ke TV

- **Mac:** `tools/theme.sh backup/theme`
- **Windows:** `tools\theme.ps1 backup\theme`

Butuh beberapa menit. Setelah itu jadwal salat muncul di bawah jam (TV perlu internet).

### 15. Nyalakan screensaver Islami

- **Mac:** `tools/venv/bin/python -I tools/tv.py 'settings put secure screensaver_components com.gathin.tvhome/.ClockDream'`
- **Windows:** `tools\venv\Scripts\python -I tools\tv.py 'settings put secure screensaver_components com.gathin.tvhome/.ClockDream'`

Saat TV menganggur, muncul jam emas, jadwal salat, dan ayat Al-Qur'an di atas foto masjid. Di setiap waktu
salat, azan berbunyi, juga saat Anda menonton YouTube atau Netflix; tombol apa saja di remote menghentikannya.

### 16. Pembersihan otomatis (opsional)

Setiap 15 hari aplikasi ini bisa menghapus file sisa (cache). TV akan meminta izin sekali. Saat ada orang di
depan TV, jalankan:

- **Mac:** `tools/venv/bin/python -I tools/tv.py 'touch /sdcard/Android/data/com.gathin.tvhome/files/clean-now'`
- **Windows:** `tools\venv\Scripts\python -I tools\tv.py 'touch /sdcard/Android/data/com.gathin.tvhome/files/clean-now'`

Tekan **Home** dan tunggu 20 detik. Saat TV bertanya **"Allow USB debugging?"**, centang **Always allow** dan
tekan **OK**. Fitur ini hanya jalan selama USB debugging menyala.

**Selesai.** Alhamdulillah.

---

## Mematikan iklan dan aplikasi bawaan (opsional)

Folder [examples](../examples) berisi daftar yang sudah diuji untuk banyak model TV. Aplikasi hanya
dinonaktifkan, tidak dihapus. Matikan hanya yang Anda pahami, sedikit demi sedikit, dan setelah setiap kelompok
pastikan Home, remote, Wi-Fi, dan HDMI masih berfungsi. Panduan lengkap (bahasa Inggris):
[CLEANYOURTV-README.md](CLEANYOURTV-README.md). Anda juga bisa meminta asisten AI melakukannya bersama Anda;
lihat [AGENTS.md](../AGENTS.md).

## Mengembalikan seperti semula

- **Kembali ke layar utama asli** (Mac; di Windows pakai `tools\venv\Scripts\python`):
  ```bash
  tools/venv/bin/python -I tools/tv.py 'pm enable com.google.android.tvlauncher'
  tools/venv/bin/python -I tools/tv.py 'pm uninstall com.gathin.tvhome'
  ```
  Di Google TV yang lebih baru, baris pertama adalah `pm enable com.google.android.apps.tv.launcherx`.
- **Nyalakan lagi aplikasi yang dinonaktifkan:** `tools/restore.sh <daftar yang sama>` (Windows: `tools\restore.ps1`).
- **Hapus tema:** `tools/theme.sh --reset` (Windows: `tools\theme.ps1 -Reset`).
- Terakhir, **USB debugging** bisa dimatikan lagi di Developer options.

## Kalau ada masalah

| Yang muncul | Yang perlu dilakukan |
|---|---|
| `timeout` atau `connection refused` saat menyambung | USB debugging belum menyala, alamat salah, atau TV dan komputer beda Wi-Fi. |
| Kotak "Allow USB debugging?" tidak muncul | Matikan lalu nyalakan lagi USB debugging, kemudian sambungkan ulang. |
| Windows memblokir skrip | Jalankan `Set-ExecutionPolicy -Scope Process Bypass` di jendela yang sama (langkah 6). |
| Jadwal salat tidak muncul | Periksa `prayer_zone` di `config.json`, pastikan TV tersambung internet, tunggu satu menit. |
| Azan tidak berbunyi | Nama file harus `azan.mp3` di `backup/theme`; kirim ulang (langkah 14). |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | Versi lain sudah terpasang: hapus dulu (`pm uninstall com.gathin.tvhome`), lalu ulangi langkah 10. |

Jawaban lain ada di [TROUBLESHOOTING.md](TROUBLESHOOTING.md) (bahasa Inggris).
