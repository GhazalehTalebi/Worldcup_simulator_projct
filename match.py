# ============================================================
# دانشجو: [غزاله طالبی ارده]
# شماره دانشجویی: [404130963]
# عنوان پروژه: شبیه ساز جهانی
# تاریخ تحویل: [1405/04/31]
# ============================================================ 

from team import Team   # وارد کردن کلاس مورد نظر

# ------------------------- کلاس Match -------------------------
class Match:
    """
    کلاس مسابقه بین دو تیم
    شامل تیم‌ها، نتیجه و وضعیت حذفی.
    """

    def __init__(self, team1, team2, is_knockout: bool = False):    # ساختن شی
        self.team1 = team1
        self.team2 = team2
        self.goals1 = 0                 # گل های تیم اول
        self.goals2 = 0                 # گل های تیم دوم
        self.winner = None              # برنده
        self.is_knockout = is_knockout  # حذفی بودن یا نبودن بازی

    def play(self):     # اجرا مسابقه
        goals1, goals2, winner = self.team1.simulate_match(self.team2, self.is_knockout)    # صدا کردن متد و ذخیره خردجی
        # بروزرسانی اطلاعات
        self.goals1 = goals1
        self.goals2 = goals2
        self.winner = winner

    def __str__(self):
        # نمایش نتیجهٔ مسابقه
        if self.is_knockout and self.winner:    # حذفی بودن و داشتن برنده
            return f"{self.team1.name} {self.goals1} - {self.goals2} {self.team2.name} (Barande : {self.winner.name})"     # نتایج و برنده
        else:
            return f"{self.team1.name} {self.goals1} - {self.goals2} {self.team2.name}"     # نتایج بدون برنده