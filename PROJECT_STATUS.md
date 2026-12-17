# Project status — CS50 AI

آخرین بازبینی: 2026-12-18

## محدوده

۱۲ پروژه‌ی اصلی در پوشه‌های شماره‌دار ریشه قرار دارند. پوشه‌ی `CS50-AI-12-Projects/` یک نسخه‌ی قدیمی و تکراری است و فعلاً فقط برای مقایسه نگه‌داری می‌شود؛ تغییرات جدید باید در پوشه‌های ریشه انجام شوند.

## وضعیت فنی

| پروژه | کد اصلی | داده/فایل تکمیلی | نکته‌ی اعتبارسنجی |
|---|---|---|---|
| Degrees | `degrees.py` | `small/` و `large/` از بسته‌ی رسمی | BFS؛ دیتاست رسمی در Git نگه‌داری نمی‌شود |
| Tic-Tac-Toe | `tictactoe.py` | `runner.py` از بسته‌ی رسمی | منطق Minimax؛ Pygame برای runner |
| Knights | `knights.py`, `logic.py`, `puzzle.py` | مثال‌های puzzle | دو فایل منطق مجزا برای مقاصد آموزشی وجود دارد |
| Minesweeper | `minesweeper.py` | `runner.py` از بسته‌ی رسمی | مدل بازی اکنون ماتریس `board` مورد انتظار runner را هم دارد |
| Heredity | `heredity.py` | `data/family.csv` نمونه | استنتاج احتمالاتی؛ ورودی نمونه کوچک است |
| PageRank | `pagerank.py` | `corpus/` نمونه | نمونه‌گیری و تکرار؛ corpus رسمی/بزرگ اختیاری است |
| Crossword | `crossword.py`, `generate.py` | `data/structure*.txt`, `data/words*.txt` از بسته‌ی رسمی | CSP، AC-3، MRV و LCV |
| Shopping | `shopping.py` | `shopping.csv` رسمی | sklearn؛ دیتاست رسمی داخل Git نیست |
| Nim | `nim.py` | `play.py` از بسته‌ی رسمی | Q-learning |
| Traffic | `traffic.py` | دیتاست GTSRB | TensorFlow؛ آموزش کامل در CI اجرا نمی‌شود |
| Parser | `parser.py` | دستور زبان و نمونه جمله‌ها | NLTK بدون نیاز به دانلود tokenizer |
| Questions | `questions.py` | corpus متنی نمونه | رتبه‌بندی TF-IDF/IDF |

## تغییرات اخیر

- فایل‌های بازیابی امن starter/data رسمی به `scripts/restore_official_assets.py` افزوده شده‌اند.
- راهنمای داده‌ها در `OFFICIAL_COURSE_ASSETS.md` قرار دارد.
- CI روی Python 3.12 اجرا می‌شود و تست‌های واحد و compileall را اجرا می‌کند.
- Minesweeper برای حالت‌های ناسازگار Sentence اعتبارسنجی سخت‌گیرانه‌تری دارد و با رابط رسمی از طریق `board` سازگارتر شده است.
- وابستگی‌های پروژه‌های دارای runner و خروجی تصویر در `requirements.txt` تکمیل شده‌اند.

## هنوز تأیید نشده

- اجرای `check50` و `style50` رسمی برای هر ۱۲ پروژه.
- اجرای همه‌ی runnerهای گرافیکی روی محیط دسکتاپ.
- آموزش کامل Traffic روی دیتاست GTSRB.
- دریافت و بازبینی تک‌تک فایل‌های ZIP رسمی روی رایانه‌ی محلی.
- یکسان بودن دقیق تمام کدها با محدودیت‌های نسخه‌ی ترم ثبت‌نامی.

## آزمون‌های خودکار

GitHub Actions: `https://github.com/KiarashMehrpour93/CS50-AI-2026/actions`

سبز شدن CI فقط نشان می‌دهد تست‌های این مخزن و بررسی syntax پاس شده‌اند؛ این نتیجه معادل نمره یا تأیید Harvard نیست.
