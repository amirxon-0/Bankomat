# 1 Kupyuralar ro'yxatini katta qiymatdan kichigacha tartiblaymiz
kupyuralar = [100000, 50000, 20000, 10000, 5000, 1000]
# 2️ Foydalanuvchidan yechmoqchi bo‘lgan summani so‘raymiz
summ = int(input("Yechmoqchi bo‘lgan summangizni kiriting (ming so‘mda): "))

# 3 Kiritilgan summa 1000 ga karrali bo‘lishi kerak (chunki eng kichik kupyura 1000)
if summ % 1000 != 0:
    print(" Iltimos, summani 1000 so‘mga karrali qilib kiriting.")
else:
    print("\n Kupyuralar taqsimoti:")
    # 4 Har bir kupyura uchun sikl ishlatamiz
    for kupyura in kupyuralar:
        # Har bir kupyura necha marta ishlatilishini hisoblaymiz
        soni = summ // kupyura

        # Agar ushbu kupyura kerak bo‘lsa (ya'ni soni > 0), ekranga chiqaramiz
        if soni > 0:
            print(f"{soni} ta {kupyura} so‘mlik")
        
        # Summadan bu kupyuralarning umumiy qiymatini ayirib tashlaymiz
        summ = summ % kupyura

    # Agar oxirida summa 0 bo‘lsa, yechim to‘liq topilgan bo‘ladi
    if summ == 0:
        print("\n✅ Pul muvaffaqiyatli taqsimlandi!")
