# HMI-PROJECT

HMI dashboard statis untuk monitoring dan simulasi operasi building management. Saat ini seluruh data dan kontrol yang ditampilkan adalah simulasi browser; tidak ada koneksi langsung ke KNXnet/IP atau PMS.

## Menjalankan lokal

Tidak ada build atau dependency yang diperlukan:

```bash
python3 -m http.server 4173
```

Buka `http://localhost:4173`.

## Validasi statis

```bash
python3 scripts/static_smoke_test.py
```

## Akun demo

| Role | Username | Password |
| --- | --- | --- |
| Housekeeping | `housekeeping` | `hk123` |
| Engineer | `engineer` | `eng123` |
| Admin | `admin` | `admin123` |

Akun tersebut hanya untuk simulasi UI. Kredensial dan role tidak memiliki kontrol keamanan di server, sehingga aplikasi tidak boleh dipublikasikan sebagai sistem produksi.

## Struktur

- `index.html` - login dan kerangka dashboard
- `css/style.css` - tampilan desktop/mobile
- `js/app.js` - data demo, role UI, kamar, alarm, dan aksi
- `js/features.js` - trend, riwayat, handover, diagnostik, dan export
- `INTEGRATION.md` - kontrak gateway dan persyaratan integrasi live
- `SECURITY.md` - pelaporan kerentanan

## Deployment

Workflow `.github/workflows/pages.yml` menerbitkan situs statis ke GitHub Pages saat push ke `main`. Situs tetap harus menyatakan bahwa data bersifat simulasi.

## Produksi

Jangan mengaktifkan kontrol live langsung dari browser. Gunakan gateway on-premises untuk KNXnet/IP dan PMS, autentikasi di server, SSE/API berotorisasi, audit tahan lama, serta perintah yang menunggu konfirmasi perangkat.

Lihat [INTEGRATION.md](INTEGRATION.md) untuk endpoint, model data, dan deployment gates.