# olmo_intelligent_library.py
import random

class OlmoIntelligentLibrary:
    def __init__(self, mother_neuron=None):
        self.mother_neuron = mother_neuron
        self.library = {}  # کتاب‌ها و صفحات به صورت {عنوان: {"text":..., "summary":..., "category":...}}
    
    def add_book(self, title, pages, category="general"):
        """صفحات کتاب رو اضافه می‌کنه"""
        self.library[title] = {"pages": pages, "category": category, "summaries": {}}
    
    def analyze_book(self, title):
        """تحلیل و خلاصه‌سازی کتاب به سبک خود Olmo"""
        if title not in self.library:
            print("کتاب موجود نیست")
            return
        book = self.library[title]
        pages = book["pages"]
        summaries = {}
        for i, page in enumerate(pages):
            # الگوریتم نصف-کتاب: هر بار از وسط شروع می‌کنه و جلو/عقب میره
            index = len(pages)//2
            step = 1
            visited = set()
            while index not in visited and 0 <= index < len(pages):
                visited.add(index)
                content = pages[index]
                # خلاصه‌سازی سبک Olmo: نگه داشتن اطلاعات مهم و تکراری‌ها
                summary = self.summarize_page(content)
                summaries[index] = summary
                # حرکت بعدی: جلو یا عقب دو صفحه
                index += step
                step = -step if step > 0 else -step + 1
        book["summaries"] = summaries
        print(f"کتاب {title} تحلیل شد و خلاصه‌ها ذخیره شدند.")
        if self.mother_neuron:
            self.send_to_mother(title)
    
    def summarize_page(self, text):
        """خلاصه‌سازی سبک Olmo (خیلی ساده شده، فقط برای نمونه)"""
        sentences = text.split(". ")
        # نگه داشتن نصف جملات برای سبک‌ترین حالت
        selected = sentences[::2]
        # سوال پرسشی برای تحریک هوش
        questions = ["چرا؟", "کجا؟", "چه چیزی؟"]
        question = random.choice(questions)
        return " ".join(selected) + f" [{question}]"
    
    def send_to_mother(self, title):
        """ارسال اطلاعات به مادرنورون"""
        book = self.library[title]
        # فرض: mother_neuron یک متد receive_summary داره
        self.mother_neuron.receive_summary(title, book["summaries"])
        print(f"خلاصه‌ها برای کتاب {title} به مادرنورون فرستاده شد.")

if __name__ == "__main__":
    # نمونه استفاده
    class DummyMother:
        def receive_summary(self, title, summaries):
            print(f"مادرنورون دریافت کرد: {title}, صفحات: {list(summaries.keys())}")

    mother = DummyMother()
    olmo = OlmoIntelligentLibrary(mother_neuron=mother)
    
    # اضافه کردن کتاب نمونه با 10 صفحه متن نمونه
    pages = [f"صفحه {i+1} متن نمونه برای آزمایش Olmo." for i in range(10)]
    olmo.add_book("کتاب نمونه", pages, category="ai")
    
    olmo.analyze_book("کتاب نمونه")
    # چاپ خلاصه‌ها
    for idx, summary in olmo.library["کتاب نمونه"]["summaries"].items():
        print(f"صفحه {idx+1} خلاصه: {summary}")
