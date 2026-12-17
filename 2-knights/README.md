# Knights — CS50 AI Project 1

این پوشه پروژه‌ی **Knights** از درس CS50 AI را شامل می‌شود. در این معماها هر شخصیت یا شوالیه است (همیشه راست می‌گوید) یا دروغ‌گو (همیشه دروغ می‌گوید). برنامه با منطق گزاره‌ای و الگوریتم **model checking** چهار معمای تمرین رسمی را حل می‌کند.

## فایل‌ها

- `puzzle.py`: نمادها و چهار پایگاه دانش `knowledge0` تا `knowledge3` و تابع اجرای برنامه.
- `logic.py`: پیاده‌سازی جمله‌های منطقی و تابع `model_check` مورد استفاده‌ی پروژه.
- `knights.py`: نمونه‌ی مستقل قبلی این پوشه؛ برای حفظ نسخه‌ی قبلی بدون تغییر باقی مانده است.
- `requirements.txt`: وابستگی‌های اضافی (این پروژه فقط از کتابخانه‌ی استاندارد Python استفاده می‌کند).

## اجرا

از داخل همین پوشه اجرا کنید:

```bash
python puzzle.py
```

خروجی مورد انتظار:

```text
Puzzle 0
    A is a Knave
Puzzle 1
    A is a Knave
    B is a Knight
Puzzle 2
    A is a Knave
    B is a Knight
Puzzle 3
    A is a Knight
    B is a Knave
    C is a Knight
```

## آزمون رسمی

پس از نصب ابزارهای CS50، دستورهای زیر را اجرا کنید:

```bash
check50 ai50/projects/2024/x/knights
style50 puzzle.py
```

اطلاعات و صورت تمرین: https://cs50.harvard.edu/ai/projects/1/knights/
