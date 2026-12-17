# Project status — CS50 AI

آخرین بازبینی: 2026-12-18

## محدوده

۱۲ پروژه‌ی اصلی در پوشه‌های شماره‌دار ریشه قرار دارند. پوشه‌ی `CS50-AI-12-Projects/` یک snapshot قدیمی و تکراری است و فعلاً فقط برای مقایسه نگه‌داری می‌شود؛ تغییرات جدید باید در پوشه‌های ریشه انجام شوند.

## وضعیت فنی

| پروژه | فایل‌های اصلی | داده/فایل تکمیلی |
|---|---|---|
| Degrees | `degrees.py` | `small/` و `large/` از بسته‌ی رسمی |
| Tic-Tac-Toe | `tictactoe.py` | `runner.py` از بسته‌ی رسمی |
| Knights | `knights.py`, `logic.py`, `puzzle.py` | مثال‌های puzzle |
| Minesweeper | `minesweeper.py` | `runner.py` از بسته‌ی رسمی؛ مدل دارای `board` دوبعدی |
| Heredity | `heredity.py` | `data/family.csv` نمونه |
| PageRank | `pagerank.py` | `corpus/` نمونه |
| Crossword | `crossword.py`, `generate.py` | `data/structure*.txt`, `data/words*.txt` |
| Shopping | `shopping.py` | `shopping.csv` رسمی |
| Nim | `nim.py` | `play.py` از بسته‌ی رسمی |
| Traffic | `traffic.py` | GTSRB جداگانه؛ OpenCV + TensorFlow |
| Parser | `parser.py` | دستور زبان و نمونه جمله‌ها |
| Questions | `questions.py` | corpus متنی نمونه |

## اصلاحات ثبت‌شده

- بازیابی starter/data رسمی با حفظ فایل‌های موجود؛ دانلود GTSRB به‌صورت انتخابی.
- Traffic با OpenCV مطابق صورت‌مسئله بازنویسی شد؛ ذخیره‌ی مدل اختیاری است.
- سازگاری مدل Minesweeper با ماتریس `board` و بررسی ناسازگاری‌های منطقی تقویت شد.
- وابستگی‌های Pygame، Pillow، OpenCV، scikit-learn، NLTK و TensorFlow مستند شده‌اند.
- CI روی Python 3.12، compileall و تست‌های رگرسیون را اجرا می‌کند.

## هنوز نیازمند تأیید

- اجرای موفق آخرین CI برای commit فعلی.
- اجرای `check50` و `style50` رسمی برای هر ۱۲ پروژه.
- اجرای runnerهای گرافیکی روی دسکتاپ.
- آموزش کامل Traffic با دیتاست کامل GTSRB.
- دریافت فایل‌های رسمی روی رایانه‌ی محلی و بازبینی محتوا.
- بررسی نسخه‌ی دقیق دوره و محدودیت‌های submission پیش از ارسال.

سبز شدن CI فقط تست‌های همین مخزن را تأیید می‌کند و معادل نمره یا تأیید Harvard نیست.
