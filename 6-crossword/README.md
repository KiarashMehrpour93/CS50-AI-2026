# Crossword

حل جدول کلمات به‌صورت مسئله‌ی CSP با محدودیت طول واژه، یکتایی کلمات و تطبیق حروف در خانه‌های مشترک.

## فایل‌ها
- `crossword.py`: ساختار جدول، متغیرها و هم‌پوشانی‌ها.
- `generate.py`: سازگاری گره‌ای، AC-3، MRV، درجه، LCV و backtracking.

## اجرا
دو فایل متنی لازم است: فایل ساختار با `#` برای خانه‌ی بسته و هر نویسه‌ی دیگر برای خانه‌ی باز؛ فایل واژگان با یک کلمه در هر خط.

```bash
python generate.py data/structure.txt data/words.txt
```

برای ذخیره‌ی تصویر، Pillow را نصب کن و مسیر PNG را هم بده:
```bash
python generate.py data/structure.txt data/words.txt solution.png
```

داده‌های رسمی ساختار و واژگان هنوز باید جداگانه دریافت شوند.
