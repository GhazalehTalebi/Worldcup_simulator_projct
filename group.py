# ============================================================
# دانشجو: [غزاله طالبی ارده]
# شماره دانشجویی: [404130963]
# عنوان پروژه: شبیه ساز جهانی
# تاریخ تحویل: [1405/04/31]
# ============================================================ 

import random               # تولید اعداد و انتخاب تصادفی
from match import Match     # وارد کردن کلاس مورد نظر

# ------------------------- کلاس Group -------------------------
class Group:
    # کلاس گروه مرحله گروهی (شامل ۴ تیم)
    """ مسئول اجرای مسابقات و به‌روزرسانی آمار تیم‌ها"""

    def __init__(self, name, teams):
        self.name = name
        self.teams = teams  # محل قرار گیری چهار تیم
        self.matches = []   # لیست مسابقات انجام شده

    #اجرای تمام مسابقات گروه و به‌روزرسانی آمار تیم‌ها
    def play_all_matches(self):
        self.matches.clear()    # پاک کردن مسابقات قبلی

        # همه بازی‌های گروه (هر تیم با ۳ تیم دیگر بازی میکند)
        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):
                # ساختن مسابقه
                match = Match(self.teams[i], self.teams[j], is_knockout=False)
                
                # اجرای مسابقه
                match.play()
                
                # ذخیرهٔ مسابقه در لیست
                self.matches.append(match)

                # به‌روزرسانی آمار گل‌ها (گل زده و گل خورده)
                match.team1.goals_for += match.goals1
                match.team1.goals_against += match.goals2
                match.team2.goals_for += match.goals2
                match.team2.goals_against += match.goals1

                # به‌روزرسانی امتیازات 
                if match.winner == match.team1:
                    match.team1.points += 3
                elif match.winner == match.team2:
                    match.team2.points += 3
                else:  # تساوی مسابقه
                    match.team1.points += 1
                    match.team2.points += 1

    def get_ranking(self):
        """رتبه‌بندی تیم‌های گروه بر اساس امتیاز، تفاضل گل و گل زده"""
        # مرتب سازی بر اساس امتیاز، تفاضل گل و گل زد
        sorted_teams = sorted(
            self.teams,
            key=lambda t: (t.points, t.goal_difference(), t.goals_for),
            reverse=True    # از بیشتر به کمتر مرتب میکنیم
        )
        # شکستن تساوی با قرعه‌کشی تصادفی (در صورت لزوم)
        i = 0
        while i < len(sorted_teams):
            j = i + 1
            while j < len(sorted_teams) and (
                sorted_teams[i].points == sorted_teams[j].points and
                sorted_teams[i].goal_difference() == sorted_teams[j].goal_difference() and
                sorted_teams[i].goals_for == sorted_teams[j].goals_for
                ): # بررسی دو به دو تیم ها از نظر امتیاز، تفاضل گل و گل زد
                j += 1
            # اگر بیش از یک تیم مساوی پیدا شد---->آنها را تصادفی بهم میریزیم
            if j - i > 1:
                subset = sorted_teams[i:j]  # جدا کردن و قرار دادن تیم های مساوی در متغیر جدید
                random.shuffle(subset)      # ترتیب را تصادفی میکنیم
                sorted_teams[i:j] = subset  #  قسمت جدا شده را به محل اولیه بر میگردانیم
            i = j 
        return sorted_teams 
    
    def advance_teams(self):
        # برگرداندن دو تیم اول گروه (صعودکنندگان به مرحلهٔ حذفی).
        ranking = self.get_ranking()
        return ranking[0], ranking[1]

    def display_table(self):
        """نمایش جدول گروه."""
        ranking = self.get_ranking()
        print(f"\n--- Group {self.name} ---")
        print("Rank  Team                Pts  GF  GA  GD")
        for idx, team in enumerate(ranking, 1):
            print(f"{idx:<5} {team.name:<20} {team.points:<3}  {team.goals_for:<2}  {team.goals_against:<2}  {team.goal_difference():<3}")
