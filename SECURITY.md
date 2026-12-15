# Security Policy

## Supported status

Satu-satunya versi yang didukung adalah versi saat ini pada branch `main`. Aplikasi ini masih merupakan prototipe dashboard statis, bukan perangkat kontrol produksi.

## Batasan demo

- Login, role, dan hak aksi hanya dijalankan di browser.
- Password demo dan audit browser tidak boleh dianggap autentikasi atau keamanan.
- Telemetri, alarm, dan respons perintah adalah data simulasi.
- Data `localStorage` dapat diubah atau dihapus oleh pengguna browser.
- Jangan menaruh kredensial KNX, PMS/BMS, OAuth, atau secret apa pun di repo atau browser.

Untuk integrasi live, gunakan gateway on-premises dan autentikasi/otorisasi server sebagaimana dijelaskan di [INTEGRATION.md](INTEGRATION.md).

## Reporting a vulnerability

Laporkan potensi kerentanan melalui private vulnerability reporting GitHub pada repo ini bila tersedia. Sertakan:

1. Dampak dan skenario eksploitasi.
2. Langkah reproduksi.
3. Versi/commit yang diuji.
4. Bukti aman dan terbatasi.

Jangan mempublikasikan credential, data tamu, atau secret dari instalasi nyata dalam laporan. Hindari pengujian terhadap sistem hidup tanpa izin tertulis.
