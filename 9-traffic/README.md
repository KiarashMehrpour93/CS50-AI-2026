# Traffic Sign Classification

این پروژه تصاویر علائم راهنمایی را به ۴۳ دسته تقسیم می‌کند. `load_data` با OpenCV تصویرها را می‌خواند، به اندازه‌ی ۳۰×۳۰ تغییر می‌دهد و به RGB تبدیل می‌کند. مدل CNN شامل دو بلوک convolution/max-pooling، یک لایه‌ی Dense و dropout است.

## یادداشت طراحی و آزمایش

این معماری یک baseline کوچک برای شروع آزمایش است. دو بلوک convolution برای یادگیری الگوهای تصویری محلی انتخاب شده‌اند؛ نرمال‌سازی پیکسل‌ها و dropout نیز برای کاهش بیش‌برازش در نظر گرفته شده‌اند. در این مخزن هنوز نتیجه‌ی یک آموزش کامل روی GTSRB اندازه‌گیری نشده است؛ پس از اجرا، دقت آزمون، loss، زمان آموزش و تغییراتی را که واقعاً امتحان کرده‌ای ثبت کن. عدد حدسی را به‌عنوان نتیجه‌ی آزمایش ننویس.

## تست loader با تصاویر ساختگی

```bash
python -m pip install -r requirements.txt
python generate_sample_data.py
python -c "from traffic import load_data; x, y = load_data('sample_data'); print(len(x), set(y))"
```

این تصاویر فقط برای تست loader هستند و دیتاست واقعی یا معیار ارزیابی مدل نیستند.

## اجرای دیتاست رسمی

```bash
python ../scripts/restore_official_assets.py --project traffic --include-traffic-data
python traffic.py gtsrb
```

برای ذخیره‌ی مدل: `python traffic.py gtsrb traffic_model.keras`.

آزمون رسمی نسخه‌ی ۲۰۲۴: `check50 ai50/projects/2024/x/traffic`.
