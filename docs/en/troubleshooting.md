# Troubleshooting Guide

- **All presets predict `HIGH`:**
  - *Cause:* Initial presets contain `9–11` word sentences while the model was trained on `2–4` word titles (`txt__char_len` outlier effect).
  - *Fix:* Test with short `2–4` word tasks (e.g., `Watch TV`, `Read book`) or shorten preset strings in `backend/app/core/presets.py`.
- **`ModuleNotFoundError: No module named 'app'`:**
  - *Fix:* Set `$env:PYTHONPATH = "$PWD\backend"` before invoking `uvicorn` or `pytest`.
- **CSV Upload Rejected (`400 Bad Request`):**
  - *Fix:* Ensure the `.csv` file is UTF-8 encoded, `<= 2 MB`, and includes a `Task` (or `assignment`/`title`/`description`) column.
