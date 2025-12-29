# intelligent_library.py
class IntelligentLibrary:
    def __init__(self):
        self.library = {
            "geology": ["Principles of Geology - Charles Lyell", "Earth: An Introduction to Physical Geology", "The Story of Earth"],
            "geography": ["Geography of the World", "Human Geography", "Physical Geography"],
            "earth_improvement": ["Sustainable Development Goals", "Restoration Ecology", "Earth Rehabilitation Techniques"],
            "anthropology": ["Cultural Anthropology", "Anthropology: The Basics", "Humans: An Introduction to Anthropology"],
            "math_basic": ["Basic Math for Everyone", "Mathematics Made Simple", "The Joy of Numbers"],
            "math_advanced": ["Advanced Calculus", "Linear Algebra Done Right", "Introduction to Topology"],
            "physics_classical": ["Fundamentals of Physics", "University Physics", "The Feynman Lectures on Physics"],
            "physics_quantum": ["Quantum Mechanics - Griffiths", "Principles of Quantum Mechanics", "Quantum Field Theory"],
            "network_security": ["Network Security Essentials", "Cryptography and Network Security", "Hacking Exposed"],
            "advertising": ["Guerrilla Marketing", "Contagious: How Things Catch On", "Made to Stick"],
            "algorithms": ["Introduction to Algorithms", "Algorithms Unlocked", "The Algorithm Design Manual"],
            "astronomy": ["Cosmos - Carl Sagan", "Astrophysics for People in a Hurry", "An Introduction to Modern Astrophysics"],
            "health": ["The Blue Zones", "How Not to Die", "Human Physiology"],
            "spirituality": ["The Power of Now", "The Untethered Soul", "Meditations"],
            "humor": ["The Big Book of Comedy", "Humor in the Workplace", "Born Standing Up"],
            "stickers": ["Awesome Sticker Sets Collection", "Emoji & Stickers for Chat", "Funny Stickers Compilation"],
            "linguistics": ["The Study of Language", "Linguistics for Dummies", "Language Universals and Linguistic Typology"],
            "mechanics": ["Engineering Mechanics", "Mechanics of Materials", "Applied Mechanics"],
            "industry": ["Industry 4.0: The Industrial Internet", "Modern Manufacturing Processes", "Smart Factories"],
            "agriculture": ["Modern Farming Techniques", "Precision Agriculture", "Sustainable Agriculture"],
            "pattern_recognition": ["Pattern Recognition and Machine Learning", "Deep Learning", "Computer Vision"],
            "hr_management": ["Human Resource Management", "Strategic HRM", "The HR Scorecard"],
            "programming": ["Python Crash Course", "Clean Code", "The Pragmatic Programmer"],
            "music": ["Music Theory for Musicians", "Composing Music", "Electronic Music Production"],
            "animation": ["The Animator's Survival Kit", "Principles of Animation", "Animation for Beginners"],
            "speech": ["Articulate: The Guide to Speaking", "Voice Training", "Public Speaking Handbook"],
            "genetics": ["Genetics: Analysis & Principles", "Introduction to Genetic Analysis", "Molecular Biology of the Gene"],
            "marketing": ["Marketing 5.0", "Influence: The Psychology of Persuasion", "Blue Ocean Strategy"],
            "business_algorithms": ["Data-Driven Business Decisions", "Algorithmic Thinking for Business", "Business Analytics"]
        }

    def list_categories(self):
        return list(self.library.keys())

    def list_books(self, category):
        return self.library.get(category, [])

    def add_book(self, category, book_title):
        if category in self.library:
            self.library[category].append(book_title)
        else:
            self.library[category] = [book_title]

    def remove_book(self, category, book_title):
        if category in self.library and book_title in self.library[category]:
            self.library[category].remove(book_title)

if __name__ == "__main__":
    lib = IntelligentLibrary()
    print("دسته‌ها:", lib.list_categories())
    for cat in lib.list_categories():
        print(f"کتاب‌های {cat}:", lib.list_books(cat))

