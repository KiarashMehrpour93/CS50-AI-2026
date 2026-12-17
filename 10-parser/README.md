# Parser

تجزیه‌ی جمله‌ی انگلیسی با دستور زبان مستقل از متن (CFG) و parser چارت NLTK.

```bash
python -m pip install -r requirements.txt
python parser.py
```

جمله‌های نمونه در `corpus/sentences.txt` هستند. این پیاده‌سازی از `TreebankWordTokenizer` استفاده می‌کند و برای توکن‌سازی به دانلود مدل یا corpus از NLTK نیاز ندارد. دستور زبان موجود واژگان تمرینی پروژه را پوشش می‌دهد و برای جمله‌های خارج از آن باید گسترش داده شود.

آزمون رسمی نسخه‌ی ۲۰۲۴: `check50 ai50/projects/2024/x/parser`.
