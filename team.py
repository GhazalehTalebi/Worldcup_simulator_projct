# ============================================================
# دانشجو: [غزاله طالبی ارده]
# شماره دانشجویی: [404130963]
# عنوان پروژه: شبیه ساز جهانی
# تاریخ تحویل: [1405/04/31]
# ============================================================ 

import random           # تولید اعداد و انتخاب تصادفی
import numpy as np      # برای توزیع پواسون 

# ------------------------- کلاس Team -------------------------
class Team:
    """کلاس تیم ملی فوتبال.
    ویژگی‌ها: نام، قدرت حمله، قدرت دفاع، رتبه، آمار گل‌ها، امتیاز و گروه.
    """

    def __init__(self, name, attack, defense, rank):
        """
        param name: نام تیم
        param attack: قدرت حمله (۱ تا ۱۰۰)
        param defense: قدرت دفاع (۱ تا ۱۰۰)
        param rank: رتبهٔ جهانی (۱ بهترین)
        """
        self.name = name
        self.attack = attack
        self.defense = defense
        self.rank = rank
        self.goals_for = 0       # گل زده (کل مسابقات)
        self.goals_against = 0   # گل خورده (کل مسابقات)
        self.points = 0          # امتیاز
        self.group = None        # نام گروه
        
    def goal_difference(self):
        """محاسبهٔ تفاضل گل"""
        return self.goals_for - self.goals_against

    def reset_stats(self):
        """بازنشانی آمار (قبل از هر شبیه‌سازی جدید)"""
        self.goals_for = 0
        self.goals_against = 0
        self.points = 0
        self.group = None

    def simulate_match(self, opponent, is_knockout = False):
        """
        شبیه‌سازی یک بازی کامل بین دو تیم
        از توزیع پواسون برای تعداد گل استفاده می‌کند
        در صورت تساوی و مرحله حذفی، وقت اضافه و پنالتی اعمال می‌شود
        """
        # محاسبه λ (میانگین گل مورد انتظار) برای هر تیم
        lambda_self = (self.attack / 100) / (1 + (1 - opponent.defense / 100)) * 0.8
        lambda_opp = (opponent.attack / 100) / (1 + (1 - self.defense / 100)) * 0.8

        # تولید تعداد گل با توزیع پواسون (با استفاده از numpy)
        goals_self = np.random.poisson(lambda_self)
        goals_opp = np.random.poisson(lambda_opp)

        # اگر مرحله حذفی و مساوی ----> وقت اضافه
        if is_knockout and goals_self == goals_opp:
            # وقت اضافه: λ را ۰.۳۳ برابر می‌کنیم
            extra_self = np.random.poisson(lambda_self * 0.33)
            extra_opp = np.random.poisson(lambda_opp * 0.33)
            goals_self += extra_self
            goals_opp += extra_opp

        # اگر باز هم مساوی و حذفی ----> پنالتی
        if is_knockout and goals_self == goals_opp:
            winner = self._penalty_shootout(opponent)
            """
            در پنالتی گل‌ها به گل‌های بازی اضافه نمی‌شوند
            گل‌های پنالتی را به صورت جداگانه نشان می‌دهیم
            گل‌ها را همان مقدار قبلی نگه می‌داریم و برنده را مشخص می‌کنیم
           """
            return goals_self, goals_opp, winner

        # مشخص کردن تیم برنده
        if goals_self > goals_opp:
            winner = self
        elif goals_opp > goals_self:
            winner = opponent
        else:
            winner = None   # تساوی در بازی گروهی

        return goals_self, goals_opp, winner
   
    # شبیه‌سازی ضربات پنالتی 
    def _penalty_shootout(self, opponent):
        """
        (پنج ضربه پنالتی + پنالتی ناگهانی در صورت لزوم)
        param opponent: تیم حریف
        return: تیم برنده
        """
        # احتمال گل شدن هر پنالتی
        def penalty_prob(team, opp):
            p = 0.75 + (team.attack - opp.defense) / 250
            return max(0.6 , min(0.9, p))

        # پنج پنالتی اول
        score_self = 0
        score_opp = 0
        for _ in range(5):
            if random.random() < penalty_prob(self, opponent):
                score_self += 1
            if random.random() < penalty_prob(opponent, self):
                score_opp += 1

        # اگر مساوی شدن ----> پنالتی ناگهانی (یک ضربه تا مشخص شدن برنده)
        while score_self == score_opp:
            if random.random() < penalty_prob(self, opponent):
                score_self += 1
            if random.random() < penalty_prob(opponent, self):
                score_opp += 1
            """
            در صورتی حلفه شکسته میشود که فقط یکی از دو تیم بتواند پنالتی را گل کند و دیگری نتواند
            """
            if score_self != score_opp:
                break

        return self if score_self > score_opp else opponent

