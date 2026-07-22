# ============================================================
# دانشجو: [غزاله طالبی ارده]
# شماره دانشجویی: [404130963]
# عنوان پروژه: شبیه ساز جهانی
# تاریخ تحویل: [1405/04/31]
# ============================================================ 

import csv           # خواندن فایل اطلاعات تیم ها
import random        # تولید اعداد و انتخاب تصادفی
import os            # برای بررسی وجود فایل
import numpy as np   # برای توزیع پواسون 
from team import Team
from group import Group
from match import Match
from knockout_stage import KnockoutStage

# ------------------------- کلاس WorldCupSimulator -------------------------
class WorldCupSimulator:
    """
    کلاس اصلی شبیه‌ساز جام جهانی
    شامل بارگذاری تیم‌ها، قرعه‌کشی، اجرای گروهی و حذفی، و شبیه‌سازی‌های متعدد
    """

    def __init__(self):
        self.teams = []            # سی و دو تیم شرکت کننده
        self.groups = []           # هشت گروه
        self.round_of_16 = None    # مرحله یک هشتم نهایی
        self.quarterfinals = None  # مرحله یک چهارم نهایی
        self.semifinals = None     # مرحله نیم نهایی
        self.final = None          # مرحله فینال
        self.champion = None       # تیم قهرمان
        self.last_bracket = None   # برای نمایش براکت آخرین شبیه‌سازی

    def load_teams_from_csv(self, filename):
        # خواندن فایل و ساخت لیست تیم‌ها
        
        if not os.path.exists(filename):        # بررسی وجود فایل
            print(f"Khata! File '{filename}' Yaft Nashod.")
            return False

        self.teams.clear()      # (در صورت اجرای مجدد)لیست تیم ها را خالی میکند
        try:                    # شروع بلوک مدیریت خطا
            with open(filename, 'r') as f:          # فایل را به صورت خواندنی بار میکند 
                reader = csv.DictReader(f)          # فایل را به صورت دیکشنری میخواند
                for row in reader:                  # یک حلقه که هر سطر را یکی یکی میخواند
                    name = row['name'].strip()      # هر ستون را میخواند و فاصله های اضافی ابتدا و انتهای رشته را حذف میکند 
                    attack = int(row['attack'])     # مقدار ستون را به عدد صحیح تبدیل میکند
                    defense = int(row['defense'])
                    rank = int(row['rank'])
                    team = Team(name, attack, defense, rank)    # یک شی جدید از کلاس Team میسازد
                    self.teams.append(team)                     # تیم ساخته شده را به لیست  تیم ها اضافه میکند
            print(f"Tedad {len(self.teams)} Tim Ba Movafaghiyat Bargozari Shod.")    # چاپ
            return True         # موفقیت آمیز بودن عملیات
        except Exception as e:  # در صورت خطا در خواندن فایل این بخش اجرا میشود
            print(f"Khata Dar Khandan File: {e}")   # چاپ خطا
            return False

    def seed_and_draw_groups(self):
        """
        قرعه‌کشی گروه‌ها بر اساس سیدبندی (رنکینگ).
        سید ۱: رتبه‌های ۱-۸
        سید ۲: رتبه‌های ۹-۱۶
        سید ۳: رتبه‌های ۱۷-۲۴
        سید ۴: رتبه‌های ۲۵-۳۲
        سپس از هر سید یک تیم به هر گروه می‌رود.
        """
        if len(self.teams) != 32:
            print("Tedad Timha Bayad 32 Adad Bashad.")
            return

        # مرتب‌سازی تیم‌ها بر اساس رتبه
        sorted_teams = sorted(self.teams, key=lambda t: t.rank)
        pots = [
            sorted_teams[0:8],
            sorted_teams[8:16],
            sorted_teams[16:24],
            sorted_teams[24:32]
        ]

        # ایجاد ۸ گروه خالی
        self.groups = [Group(chr(65 + i), []) for i in range(8)]  # (A تا H) 

        # برای هر سید، تیم‌ها را تصادفی می‌کنیم و به گروه‌ها تخصیص می‌دهیم
        for pot in pots:
            shuffled = pot[:]                       # یک کپی از سید برمیدارد
            random.shuffle(shuffled)                # ترتیب تیم ها رو به صورت تصادفی به هم میزند
            for i, team in enumerate(shuffled):     # پیمایش در تیم ها
                self.groups[i].teams.append(team)   # تیم را به گروه اضافه میکند
                team.group = self.groups[i].name    # نام گروه را در خود تیم ذخیره می‌کنیم

        print("Ghor e Keshi Grouh ha Anjam Shod.")

    def run_group_stage(self):
        """اجرای مرحله گروهی و نمایش جدول هر گروه"""
        if not self.groups:         # در صورت  ساخته نشدن  گروه ها
            print("Ebteda Ghor e Keshi Grouh ha Ra Anjam Dahid!")
            return
        # قبل از شروع، آمار تیم‌ها را بازنشانی می‌کنیم
        for team in self.teams:
            team.reset_stats()
        # اجرا مسابقات برای هر گروه و نمایش جدول گروه
        for group in self.groups:
            group.play_all_matches()
            group.display_table()

    def setup_knockout_bracket(self):
        """
        ساخت براکت حذفی بر اساس قانون فیفا:
        A1 vs B2, C1 vs D2, E1 vs F2, G1 vs H2
        B1 vs A2, D1 vs C2, F1 vs E2, H1 vs G2
        """
        # ابتدا رتبه‌بندی هر گروه را می‌گیریم
        firsts = {}     # تیم های اول هر گروه
        seconds = {}    # تیم های دوم هر گروه
        for group in self.groups:   # پیمایش در هشت گروه
            first, second = group.advance_teams() # صدا کردن متد و ذخیره سازی
            firsts[group.name] = first  # در دیکشنری یک کلید به نام گروه مد نظر میسازد و مقدار دهی میکند
            seconds[group.name] = second
      

        # مسابقات یک‌هشتم
        r16_matches = [
            (firsts['A'], seconds['B']),
            (firsts['C'], seconds['D']),
            (firsts['E'], seconds['F']),
            (firsts['G'], seconds['H']),
            (firsts['B'], seconds['A']),
            (firsts['D'], seconds['C']),
            (firsts['F'], seconds['E']),
            (firsts['H'], seconds['G']),
        ]

        self.round_of_16 = KnockoutStage("Round of 16")                         # ساخت شی جدید
        for t1, t2 in r16_matches:                                              # برداشتن تک تک جفت های مسابقه
            self.round_of_16.matches.append(Match(t1, t2, is_knockout=True))    # برای هر جفت یک مسابقه حذفی میسازد و به لیست مسابقات مرحله اضافه میکند 

    def run_knockout_stage(self,show_only_final = False):
        """اجرای تمام مراحل حذفی و تعیین قهرمان"""
        if not self.round_of_16:    # ساخته نشدن براکت حذفی
            print("Beraket Hazfi Sakhte Nashode Ast!")
            return

        # یک‌ هشتم
        self.round_of_16.play_round()                   # اجرا هر مسابقه و محاسبه نتیجه و تشخیص برنده
        winners_r16 = self.round_of_16.get_winners()    # لیست هشت تیم برنده

        # ساخت یک‌ چهارم
        self.quarterfinals = KnockoutStage("Quarterfinals") # ساخت شی جدید
        qf_pairs = [
            (winners_r16[0], winners_r16[2]),
            (winners_r16[1], winners_r16[3]),
            (winners_r16[4], winners_r16[6]),
            (winners_r16[5], winners_r16[7]),
        ]   # لیست هشت تیم برنده 
        for t1, t2 in qf_pairs:     # ساخت مسابقه حذفی برای هر جفت تیم
            self.quarterfinals.matches.append(Match(t1, t2, is_knockout=True))  

        # اجرای یک‌ چهارم
        self.quarterfinals.play_round()                 # اجرا هر مسابقه و محاسبه نتیجه و تشخیص برنده
        winners_qf = self.quarterfinals.get_winners()   # لیست چهار تیم برنده

        # ساخت نیمه‌نهایی
        self.semifinals = KnockoutStage("Semifinals")   # ساخت شی جدید
        sf_pairs = [
            (winners_qf[0], winners_qf[1]),
            (winners_qf[2], winners_qf[3]),
        ]   # لیست چهار تیم برنده 
        for t1, t2 in sf_pairs: # ساخت مسابقه حذفی برای هر جفت تیم
            self.semifinals.matches.append(Match(t1, t2, is_knockout=True))

        # اجرای نیمه‌ نهایی
        self.semifinals.play_round()                # اجرا مسابقات
        winners_sf = self.semifinals.get_winners()  # دو تیم برنده

        # ساخت فینال
        self.final = KnockoutStage("Final")     # ساخت شی جدید
        self.final.matches.append(Match(winners_sf[0], winners_sf[1], is_knockout=True))    # ساخت مسابقه حذفی برای دو جفت تیم

        # اجرای فینال
        self.final.play_round()     # اجرا مسابقه
        self.champion = self.final.get_winners()[0] if self.final.get_winners() else None   # None <----انتخاب برنده فینال به عنوان قهرمان جام جهانی ،اگر برنده ای نبود

        # ذخیره براکت به صورت متن برای نمایش
        self.last_bracket = self._build_bracket_text()
        
        if show_only_final:
            print("\n" + "="*50)
            print("FINAL:")
            for match in self.final.matches:    # حلقه بررسی مسابقه فینال
                print(f"{match.team1.name}  {match.goals1} - {match.goals2}  {match.team2.name}")
                print(f"\n🏆 Ghareman Jame Jahani: {self.champion.name} 🏆")    # نمایش پیام قهرمانی
        else:
                print(f"\n🏆 Ghareman Jame Jahani: {self.champion.name} 🏆")    # نمایش پیام قهرمانی

    def _build_bracket_text(self):
        """ساخت متن براکت حذفی برای نمایش"""
        lines = []
        if self.round_of_16:    # اگر مرحله یک هشتم وجود دارد، نام مرحله و نتایج را به لیست اضافه میکند
            lines.append("Round of 16:")
            for m in self.round_of_16.matches:
                lines.append(f"  {m}")
        if self.quarterfinals:  # اگر مرحله یک چهارم وجود دارد، نام مرحله و نتایج را به لیست اضافه میکند
            lines.append("\nQuarterfinals:")
            for m in self.quarterfinals.matches:
                lines.append(f"  {m}")
        if self.semifinals:     # اگر مرحله نیمه نهایی وجود دارد، نام مرحله و نتایج را به لیست اضافه میکند
            lines.append("\nSemifinals:")
            for m in self.semifinals.matches:
                lines.append(f"  {m}")
        if self.final:          # اگر مرحله فینال وجود دارد، نام مرحله و قهرمان را به لیست اضافه میکند
            lines.append("\nFinal:")
            for m in self.final.matches:
                lines.append(f"  {m}")
            if self.champion:   # قهرمان
                lines.append(f"\nChampion: {self.champion.name}")
        return "\n".join(lines)

    def run_full_simulation(self,show_only_final = False):
        """اجرای کامل جام (گروهی + حذفی)"""
        # بازنشانی کامل آمار تیم‌ها برای شروع شبیه سازی جدید
        for team in self.teams:
            team.reset_stats()
        
        if show_only_final:
            for group in self.groups:       # حلقه برای پیمایش هشت گروه
                group.play_all_matches()    # اجرا مسابقه
        else:
            self.run_group_stage()          # اجرا و نمایش مرحله گروهی
   
        self.setup_knockout_bracket()                               # اجرا براکت حذفی
        self.run_knockout_stage(show_only_final=show_only_final)    # اجرا مراحل حذفی

    # شبیه‌ سازی ۱۰۰۰ باره و محاسبه درصد قهرمانی هر تیم
    def most_likely_champion(self, num_simulations = 1000):
        if num_simulations <= 0:    # اگر تعداد شبیه‌ سازی منفی یا صفر باشد
            print("Tedad Shabih Sazi Bayad Mosbat Bashad!")
            return

        champion_counts = {team.name: 0 for team in self.teams}     # ساخت یک دیکشنری که کلید آن نام تیم و مقدار آن تعداد قهرمانی ها = 0 است

        for i in range(num_simulations):    # تعداد تکرار حلقه = تعداد شبیه سازی
            for team in self.teams:         # سی و دو تیم را تک تک بر میدارد
                team.reset_stats()          # متد مربوطه (گل زده، خورده و....) را ریست میکند

            # قرعه‌کشی مجدد گروه‌ها
            self.seed_and_draw_groups()     # انجام قرعه کشی گروه ها
            self.run_group_stage()          # اجرا مرحله گروهی و نمایش جدول هر گروه
            self.setup_knockout_bracket()   # ساخت براکت مراحل حذفی
            self.run_knockout_stage()       # اجرا مراحل حذفی و تشخیص قهرمان
            
            if self.champion:   # اگر قهرمان مشخص شده باشد 
                champion_counts[self.champion.name] += 1    # یک عدد به شمارش  قهرمانی آن تیم اضافه میشود

        print(f"\nShabih Sazi{num_simulations} Bar Anjam Shod.")
        print("Darsad Ghahremani Har Tim:")
        
        sorted_counts = sorted(champion_counts.items(), key=lambda x: x[1], reverse=True)   # تبدیل دیکشنری به لیستی از تاپل ها، مرتب سازی نزولی و ذخیره سازی
        for name, count in sorted_counts:   # پیمایش لیست
            if count > 0:   # تیم هایی که فقط یک بار قهرمان شدند
                percent = (count / num_simulations) * 100   # محاسبه درصد قهرمانی
                print(f"{name}: {percent:.2f}%")    # نمایش نام تیم و درصد قهرمانی با دو رقم اعشار

    def display_bracket(self):
        # نمایش براکت حذفی آخرین شبیه‌سازی
        if self.last_bracket:
            print("\n--- Knockout Bracket ---")
            print(self.last_bracket)
        else:
            print("Hich Beraketi Mojoud Nist! Ebteda Yek Shabih Sazi e Kamel Ejra Konid.")

