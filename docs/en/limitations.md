# Limitations & Claim Boundaries

1. **Out-of-Distribution Length Bias (Live Testing Finding):** Because `daily_life_tasks_10000.csv` uses short `2–4` word titles and the model includes `txt__char_len` and `txt__word_cnt`, long `> 8` word inputs shift predictions strongly toward `HIGH`.
2. **Low-Class Precision (`0.6266`):** Inverse-frequency class weighting boosts `low` recall (`0.8959`) at the expense of precision.
3. **No Numeric Deadline Feature:** `deadline_note` is a UI context field only and is not fed into the ONNX tensor.
4. **English Domain Scope:** Indonesian task descriptions fall outside the trained 128-token TF-IDF vocabulary.
5. **Incomplete Primary Upstream Metadata:** Upstream URLs for OULAD and `task_scheduling_priority` (`ziya07/cloud-task-scheduling-dataset`) are verified, while the original Kaggle URL and license for `daily_life_tasks_10000.csv` remain unrecorded in local logs.
6. **Claim Boundaries:** Does not claim automated LMS/calendar sync, completion-time estimation, or campus production readiness.
