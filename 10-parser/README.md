# Parser

تجزیه‌ی جمله‌ی انگلیسی با دستور زبان مستقل از متن (CFG) و NLTK ChartParser.

```bash
python -m pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab
python parser.py
```

تابع `preprocess` از `nltk.word_tokenize` استفاده می‌کند و توکن‌هایی را نگه می‌دارد که حداقل یک حرف الفبایی داشته باشند. گرامر فعلی واژگان و ساختارهای starter رسمی را پوشش می‌دهد؛ جمله‌های جدید ممکن است به قواعد بیشتری نیاز داشته باشند.

آزمون رسمی نسخه‌ی ۲۰۲۴: `check50 ai50/projects/2024/x/parser`.
