# Panduan Pemecahan Masalah (`Troubleshooting`)

- **Semua preset keluar `HIGH`:**
  - *Penyebab:* Preset awal memakai kalimat `9–11` kata sementara model dilatih pada tugas singkat `2–4` kata (fitur `txt__char_len` menjadi *outlier*).
  - *Solusi:* Uji dengan tugas singkat 2–4 kata (misalnya `Watch TV`, `Read book`) atau perpendek teks di `backend/app/core/presets.py`.
- **`ModuleNotFoundError: No module named 'app'`:**
  - *Solusi:* Jalankan `$env:PYTHONPATH = "$PWD\backend"` sebelum `uvicorn` atau `pytest`.
- **CSV Upload ditolak (`400 Bad Request`):**
  - *Solusi:* Pastikan berkas `.csv` ber-encoding UTF-8, `<= 2 MB`, dan memiliki kolom `Task` (atau `assignment`/`title`/`description`).
