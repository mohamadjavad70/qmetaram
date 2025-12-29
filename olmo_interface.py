# olmo_interface.py
# کتابخونه‌ای برای اتصال Olmo (اولاما) به مادرنورون با زبان ریاضی

class OlmoInterface:
    def __init__(self):
        self.memory = {}  # ذخیره تحلیل‌ها
        self.categories = ['programmer', 'ai', 'quantum', 'math', 'security', 'business']
        print("OlmoInterface آماده به اتصال به مادرنورون است.")

    def receive_input(self, text):
        """
        دریافت متن و تبدیل به نمایش ریاضی ساده
        """
        math_repr = self.text_to_math(text)
        return math_repr

    def text_to_math(self, text):
        """
        شبیه‌سازی ترجمه متن به ریاضیات خودش
        """
        # مثال ساده: طول کلمات و تعداد حروف -> بردار عددی
        return [len(word) for word in text.split()]

    def analyze_and_classify(self, math_vector, text=None):
        """
        تحلیل بردار ریاضی و دسته‌بندی
        """
        score = sum(math_vector)
        if score % 6 == 0:
            category = 'programmer'
        elif score % 6 == 1:
            category = 'ai'
        elif score % 6 == 2:
            category = 'quantum'
        elif score % 6 == 3:
            category = 'math'
        elif score % 6 == 4:
            category = 'security'
        else:
            category = 'business'

        if text:
            self.memory[text] = {'vector': math_vector, 'category': category}
        return category

    def summarize_book(self, pages):
        """
        الگوی خلاصه‌سازی: نصف کتاب، تحلیل با بردار ریاضی
        """
        if not pages:
            return []

        mid = len(pages) // 2
        selected_pages = pages[mid::2]  # بررسی صفحات یکی در میان
        summaries = [self.text_to_math(p) for p in selected_pages]
        return summaries

    def save_memory(self):
        """
        ذخیره‌سازی اطلاعات به سبک خودش
        """
        print("تمام تحلیل‌ها و بردارهای ریاضی ذخیره شدند.")
        return self.memory


if __name__ == "__main__":
    olmo = OlmoInterface()

    # نمونه کتاب 10 صفحه‌ای
    book_pages = [f"صفحه {i+1} متن نمونه" for i in range(10)]

    summaries = olmo.summarize_book(book_pages)
    print("بردارهای ریاضی صفحات انتخاب شده:", summaries)

    for text in book_pages:
        math_vec = olmo.receive_input(text)
        category = olmo.analyze_and_classify(math_vec, text)
        print(f"{text} -> دسته: {category}")

    mem = olmo.save_memory()
    print("حافظه Olmo:", mem)
