# Clear TV Islamic

<p><b>Bahasa Indonesia</b> · <a href="README.en.md">English</a> · <a href="docs/INSTALL.id.md">Panduan pemasangan langkah demi langkah</a></p>

Versi Indonesia dari [Pokka99/cleartv-Islamic](https://github.com/Pokka99/cleartv-Islamic): jadwal salat Kemenag, teks Indonesia, dan foto masjid Tanah Suci serta Indonesia.

**Android TV atau Google TV Anda jadi cepat dan tanpa iklan, dengan jadwal salat Indonesia, azan di setiap waktu
salat, ayat Al-Qur'an, dan foto masjid yang indah.**

Clear TV Islamic membuang aplikasi bawaan yang tidak perlu dan iklan dari TV lewat Wi-Fi, tanpa root dan bisa
dibatalkan, lalu mengganti layar utama yang penuh iklan dengan layar kaca yang ringan.

**Baru pertama kali? Ikuti [panduan pemasangan langkah demi langkah](docs/INSTALL.id.md)**: tanpa coding, tanpa
Android SDK, kira-kira 30 menit.

## Yang Anda dapat

- **Jadwal salat Kemenag** untuk kota atau kabupaten mana pun di Indonesia, di bawah jam: Subuh, Dzuhur, Ashar,
  Maghrib, Isya, dengan hitung mundur. Diambil dari [api.myquran.com](https://api.myquran.com) untuk 13 bulan ke
  depan dan disimpan di TV.
- **Azan di setiap waktu salat**, di layar utama, di screensaver, dan di atas aplikasi lain seperti YouTube atau
  Netflix. Tombol apa saja di remote menghentikannya. TV harus menyala.
- **Screensaver Islami:** jam emas, jadwal salat, dan ayat Al-Qur'an beserta terjemahan Kemenag RI.
- **16 foto masjid:** Ka'bah, Masjidil Haram, Nabawi, Quba, Qiblatain, Al-Aqsa, Kubah As-Sakhrah, Umayyah,
  Al-Azhar, Istiqlal, Baiturrahman, Demak, Menara Kudus, Al-Mashun, Al-Jabbar, dan Masjid Raya Sumatera Barat.
  Berganti tiap 5 menit di layar utama.
- **Bersih dan ringan:** iklan dan pelacak dimatikan, cache aplikasi bisa dibersihkan otomatis tiap 15 hari,
  dan aplikasi bisa disusun dengan remote (tahan **OK**, pilih **Move**).

Tangkapan layar di bawah berasal dari versi asli (foto masjid dan nama waktu salatnya berbeda).

| | |
|---|---|
| ![Layar utama](docs/screenshots/islamik-home.jpg) | ![Semua aplikasi](docs/screenshots/islamik-grid.jpg) |
| *Layar utama* | *Semua aplikasi* |
| ![Menu Inputs](docs/screenshots/islamik-inputs.jpg) | ![Screensaver Islami](docs/screenshots/screensaver-islamik.jpg) |
| *Menu Inputs* | *Screensaver Islami* |
| ![Layar azan](docs/screenshots/azan.jpg) | ![Azan di atas aplikasi lain](docs/screenshots/azan-over-apps.jpg) |
| *Layar azan* | *Azan di atas aplikasi lain* |

## Cara memasang

**Tanpa coding:** ikuti [panduan pemasangan](docs/INSTALL.id.md). Ia memasang `dist/clear-tv-islamic.apk` yang
sudah siap, jadi cukup Python, tanpa Java atau Android SDK.

**Dengan asisten AI** (Claude Code, Codex, Cursor, Copilot…): buka repo ini dan minta pasang di TV Anda.
[AGENTS.md](AGENTS.md) menjelaskan cara melakukannya dengan aman.

Ringkasnya (Mac/Linux):

```bash
python3 -m venv tools/venv && tools/venv/bin/pip install -r tools/requirements.txt
export TV_HOST=192.168.1.50                                   # alamat IP TV Anda
APK=dist/clear-tv-islamic.apk launcher/build-and-install.sh   # pasang dan jadikan Home
python3 tools/pilih-kota.py                                   # pilih kota/kabupaten
tools/theme.sh backup/theme                                   # kirim tema, azan, dan foto
```

## Pengaturan tema

Tema adalah folder berisi `config.json`. [themes/indonesia](themes/indonesia/config.json) sudah siap dipakai:

- `prayer_zone`: ID kota/kabupaten dari myQuran (bawaan `1301`, Kota Jakarta). Ganti dengan
  `python3 tools/pilih-kota.py`. Kosongkan untuk mematikan semua fitur Islami. Zona waktu TV harus sesuai
  (WIB/WITA/WIT).
- `azan`: `false` mematikan azan. `azan.mp3` dan `azan-subuh.mp3` bisa diganti rekaman Anda sendiri.
- `wallpaper_minutes`: selang ganti foto.
- `masjid/`: foto masjid, kreditnya di [CREDITS.md](themes/indonesia/CREDITS.md).
- `dock_apps`: empat aplikasi di baris bawah.

Pengaturan lain ada di [themes/README.md](themes/README.md) (bahasa Inggris).

## TV yang didukung

Android TV dan Google TV, Android 8 ke atas, baik TV-nya sendiri maupun box yang dicolok ke TV.
[docs/DEVICES.md](docs/DEVICES.md) berisi model yang sudah diuji. Versi Indonesia ini baru diuji di TV TCL
Android 9. TV LG (webOS) dan Samsung (Tizen) tidak bisa; colokkan Google TV atau Android TV box ke port HDMI.

## Kredit dan lisensi

- Berbasis [Clear TV Islamic](https://github.com/Pokka99/cleartv-Islamic) dan
  [CleanYourTV](https://github.com/Gathin23/cleanyourtv) © 2026 Gathin, lisensi MIT ([LICENSE](LICENSE)).
- Jadwal salat dari [api.myquran.com](https://api.myquran.com) (data Kemenag). Teks Al-Qur'an dan terjemahan
  Kemenag RI lewat [quran.com](https://quran.com).
- Foto masjid berlisensi bebas, kreditnya tampil di layar dan di [CREDITS.md](themes/indonesia/CREDITS.md).
- Rekaman azan: Ustaz Asri Ibrahim (Rabbani) dan "Adzan Subuh Merdu". Pemilik repo asal menyatakannya bebas
  dibagikan.
- Huruf Outfit: SIL Open Font License (`launcher/FONT-LICENSE-OFL.txt`). Ikon Inputs: Material Icons (Apache 2.0).
