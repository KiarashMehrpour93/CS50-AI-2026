# Crossword

حل جدول کلمات به‌صورت CSP با محدودیت طول، یکتایی واژه و حروف مشترک. حل‌گر از node consistency، AC-3، MRV، degree heuristic، LCV و backtracking استفاده می‌کند.

## اجرای نمونه

```bash
python generate.py data/structure.txt data/words.txt
```

برای ذخیره‌ی تصویر، Pillow را نصب کن و مسیر PNG را هم بده:

```bash
python -m pip install -r requirements.txt
python generate.py data/structure.txt data/words.txt solution.png
```

فایل‌های نمونه‌ی مخزن فقط یک جدول ۲×۲ کوچک‌اند. داده‌های رسمی را با `python ../scripts/restore_official_assets.py --project crossword` دریافت کن.

آزمون رسمی نسخه‌ی ۲۰۲۴: `check50 ai50/projects/2024/x/crossword`.
