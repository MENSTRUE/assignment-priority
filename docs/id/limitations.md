# Keterbatasan & Batas Klaim

1. **Out-of-Distribution Length Bias (Temuan Uji Live):** Dataset latih (`daily_life_tasks_10000.csv`) berisi judul tugas singkat (`2–4` kata). Input kalimat panjang (`> 8` kata) menggeser *z-score* `txt__char_len` dan `txt__word_cnt`, mendorong prediksi ke `HIGH`.
2. **Precision Kelas `LOW` (`0,6266`):** Bobot kelas menaikkan *recall* `low` (`0,8959`) dengan konsekuensi *false positive* dari sebagian tugas `medium`.
3. **Tanpa Fitur Tenggat Numerik:** `deadline_note` hanya ditampilkan di antrean UI dan belum masuk ke tensor input model.
4. **Domain Bahasa Inggris:** Tugas berbahasa Indonesia tidak terwakili di kosakata TF-IDF latih.
5. **Verifikasi Lisensi Formal Kaggle:** Seluruh 3 tautan sumber hulu sudah terverifikasi (`ahsankhan999/ai-task-priority-prediction-dataset`, `ziya07/cloud-task-scheduling-dataset`, dan OULAD), namun teks lisensi kedua dataset Kaggle belum tercatat otomatis di `reports/dataset_audit.json`.
6. **Batas Klaim:** Tidak mengklaim sinkronisasi LMS/kalender otomatis, estimasi durasi pengerjaan, atau kesiapan produksi kampus.
