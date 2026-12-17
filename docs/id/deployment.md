# Panduan Deployment

## 1. Konfigurasi Lingkungan
Salin `.env.example` ke `.env` bila ingin mengubah `HOST`, `PORT`, `MODEL_PATH`, atau `ENCODER_PATH`.

## 2. Menjalankan Lokal / Single-Node
1. Jalankan `npm run build` di `frontend/` untuk membangun `frontend/dist/`.
2. Jalankan `uvicorn app.main:app --host 127.0.0.1 --port 8000` (atau di balik *reverse proxy* HTTPS).

## 3. Keamanan & Readiness Checklist
- **Status:** Prototipe riset siap pakai lokal (*single-node CPU*).
- **Keamanan:** Teks tugas dan CSV diproses di RAM tanpa disimpan ke disk; unggahan CSV dibatasi `2 MB` / `100` baris. Untuk hosting publik, aktifkan TLS/HTTPS, batasi CORS origin, dan tambahkan *rate limiting*.
