# ============================================================
# دانشجو: [غزاله طالبی ارده]
# شماره دانشجویی: [404130963]
# عنوان پروژه: شبیه ساز جهانی
# تاریخ تحویل: [1405/04/31]
# ============================================================ 

from match import Match     # وارد کردن کلاس مورد نظر

# ------------------------- کلاس KnockoutStage -------------------------
class KnockoutStage:
    """کلاس مدیریت یک مرحله خاص از مراحل حذفی """
    
    def __init__(self, round_name):
        self.round_name = round_name    # نام مرحله
        self.matches = []  # تمام مسابقات این مرحله

    def play_round(self):
        # انجام تمام مسابقات این مرحله
        for match in self.matches:  # اجرا تک تک مسابقات
            match.play()            # Match از کلاس play صدا کردن متد 

    def get_winners(self):
        # برگرداندن لیست تیم‌های برنده به ترتیب
        return [m.winner for m in self.matches if m.winner is not None]

    def display_results(self):
        # چاپ خلاصه نتایج مرحله
        print(f"\n--- {self.round_name} ---")
        for match in self.matches:
            print(match)
