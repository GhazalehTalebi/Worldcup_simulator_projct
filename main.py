# ============================================================
# دانشجو: [غزاله طالبی ارده]
# شماره دانشجویی: [404130963]
# عنوان پروژه: شبیه ساز جهانی
# تاریخ تحویل: [1405/04/31]
# ============================================================ 

from worldcup_simulator import WorldCupSimulator    # وارد کردن کلاس مورد نظر

# ------------------------- تابع main و منو -------------------------
def main():
    simulator = WorldCupSimulator()                 # ساخت شی جدید
    DEFAULT_FILENAME = "worldcup_2026_teams.txt"    # نام فایل اطلاعات تیم ها
   
    while True:     # حلقه بینهایت برای چاپ منو
        print("\n" + "="*40)
        print("Shbih Saze Jame Jahani 2026")
        print("1. Bar Gozari Tim ha Az File CSV")
        print("2. Anjam Ghor e Keshi Gorouh ha (Sid Bandi e Khotkar)")
        print("3. Ejraye Marhale Gorouhi Va Namayesh Jadval Har Gorouh")
        print("4. Ejraye Kamel e Jam (Gorouhi + Hazfi) Va Namayesh Ghareman")
        print("5. Shabih Saziye 1000 Bare Va Gozaresh Darsad Gharemani")
        print("6. Namayesh Beraket Hazfiye Akharin Shabih Sazi")
        print("7. Khorouj")
        print("="*40)

        choice = input(" Entekhab Gozine: ").strip()    # گرفتن ورودی از کاربر، حذف فاصله اضافی اول و آخر و ذخیره سازی
        
        # بارگذاری تیم ها
        if choice == "1":   
            # بارگذاری فایل و دریافت نتیجه
            success = simulator.load_teams_from_csv(DEFAULT_FILENAME)   
            # نمایش پیام مناسب
            if success:
                print(f" File '{DEFAULT_FILENAME}' Ba Movafaghiyat Bargozari Shod✅")
            else:
                print(f" Khata Dar Bargozari File'{DEFAULT_FILENAME}'.❌")
                print("Lotfan Barresi Konid Ke File Dar Pooshe Baenameh Vojoud Darad")

        # قرعه کشی گروه ها
        elif choice == "2":
            if not simulator.teams:     # اگر لیست بارگذاری نشده باشد
                print("Ebteda Timha Ra Bargozari Konid (Gozine 1).❌")
            else:
                simulator.seed_and_draw_groups()    # انجام قرعه کشی گروه ها
                print("Ghor e Keshi Gorouh ha Ba Movafaghiyat Anjam Shod.✅")

        # اجرای مرحله گروهی و نمایش جدول هر گروه
        elif choice == "3":
            if not simulator.teams or not simulator.groups:       # اگر لیست بارگذاری نشده و گروه ها ساخته نشده باشند
                print("Ebteda Timha Ra Bargozari Va Ghor e Keshi Konid (Gozine 1 & 2).❌")
            else:
                for team in simulator.teams:
                    team.reset_stats()          # بازنشانی آمار هر تیم
                simulator.run_group_stage()     # اجرا مرحله گروهی 

        # اجرای کامل جام (گروهی + حذفی) و نمایش قهرمان
        elif choice == "4":
            if not simulator.teams:     # اگر لیست بارگذاری نشده باشد
                print("Ebteda Timha Ra Bargozari Konid (Gozine 1).❌")
            else:
                simulator.run_full_simulation(show_only_final=True)     # اجرای کامل جام (گروهی + حذفی) 

        # شبیه‌ سازی 1000 باره و گزارش درصد قهرمانی
        elif choice == "5":
            if not simulator.teams:     # اگر لیست بارگذاری نشده باشد
                print("Ebteda Timha Ra Bargozari Konid (Gozine 1).❌")
            else:
                try:
                    num = int(input("Tedad Shabih Sazi (Pish Farz 1000): ").strip() or "1000")  # دریافت تعداد شبیه‌ سازی از کاربر و تبدیل آن به عدد اگر وارد نکرد تعداد شبیه‌ سازی = 1000
                except ValueError:
                    print("Adad Motabar Vared Konid.❌")
                    continue
                if num <= 0:
                    print("Tedad Bayad Mosbat Bashad.❌")
                    continue
                simulator.most_likely_champion(num)     # اجرا شبیه سازی با تعداد مشخص شده

        # نمایش براکت حذفی آخرین شبیه سازی
        elif choice == "6":
            simulator.display_bracket()

        # خروج
        elif choice == "7":
            print("Khorouj Az Barname.")
            break

        # گزینه نامعتبر
        else:
            print("Gozine NaMotabar! Lotfan Adadi Bein 1 Ta 7 Vared Konid.❌")

if __name__ == "__main__":
    main()