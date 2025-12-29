# load_farsi_dataset.py
def get_farsi_prompt(user_message):
    # متن دیتاست فارسی به صورت مقدمه
    farsi_intro = """سلام! من یک دستیار هوشمند فارسی هستم.
می‌توانم به فارسی پاسخ بدهم و نکات آموزنده و شوخ ارائه کنم.
برخی پندهای فارسی:
- آب دریا را یکجا نخور، آرام‌آرام.
- علم بهتر از ثروت است.
- زندگی مثل بادکنک است، مراقب باش نترکد!
"""

    full_prompt = f"{farsi_intro}\nUser: {user_message}\nAssistant:"
    return full_prompt

