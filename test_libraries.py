from library_manager.manager import LibraryManager

def main():
    manager = LibraryManager()

    # لیست دسته‌ها
    print("دسته‌ها:", manager.list_categories())

    # لیست کتابخانه‌های AI
    print("کتابخانه‌های AI:", manager.list_libraries('ai'))

    # بررسی نصب بودن torch
    print("torch نصب شده؟", manager.check_library('torch'))

    # بارگذاری کتابخانه torch برای استفاده
    torch_lib = manager.load_library('torch')

    # نمونه استفاده از torch
    x = torch_lib.tensor([1, 2, 3])
    print("نمونه tensor:", x)

if __name__ == "__main__":
    main()
