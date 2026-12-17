# Questions

سامانه‌ی بازیابی متن با TF-IDF برای رتبه‌بندی فایل‌ها و IDF/query-term-density برای رتبه‌بندی جمله‌ها.

## نصب و اجرا

```bash
python -m pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab stopwords
python questions.py corpus
```

این پروژه به corpus متنی نیاز دارد؛ نمونه‌های `corpus/ai.txt` و `corpus/ml.txt` برای آزمایش اولیه هستند. توابع `load_files`, `tokenize`, `compute_idfs`, `top_files` و `top_sentences` مطابق قرارداد تکلیف پیاده‌سازی شده‌اند.

آزمون رسمی نسخه‌ی ۲۰۲۴: `check50 ai50/projects/2024/x/questions`.
