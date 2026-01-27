# Jadval Anatomiyasi

Har qanday ma'lumotlar bazasining yurak qismi jadvaldir. Jadvalni oddiy elektron jadval (masalan, Excel) deb tasavvur qilishingiz mumkin, lekin asosiy farqi shundaki, bu jadvallar kompyuter tizimi tomonidan boshqariladi va ularning har bir elementi aniq ma'noga ega.

## Jadval nima?

Jadvallar odatda bitta mavzu yoki yo'nalishga oid ma'lumotlarni saqlash uchun ishlatiladi. Masalan:

- **Customers** jadvali - faqat mijozlar haqidagi ma'lumotlar
- **Products** jadvali - faqat mahsulotlar haqidagi ma'lumotlar
- **Employees** jadvali - faqat xodimlar haqidagi ma'lumotlar

Jadvalning asosiy maqsadi - o'xshash ma'lumotlarni bir joyda, tizimli ravishda saqlash.

## Jadvalning tuzilishi

Har bir jadval uchta asosiy komponentdan iborat:

### 1. Jadval nomi (Table Name)
Jadval nomi uning mazmunini aniq ifodalashi kerak. Yaxshi jadval nomlari:
- Qisqa va tushunarli bo'ladi
- Ko'plik shaklida yoziladi (mijozlar, mahsulotlar, buyurtmalar)
- Underscore (_) bilan so'zlarni ajratish tavsiya etiladi

### 2. Ustunlar (Columns)
Ustunlar - jadvalning ustunalri bo'lib, ma'lumot turlarini belgilaydi. Har bir ustun:

- Ma'lum bir turdagi ma'lumotni saqlaydi (masalan, name, age, date)
- O'ziga xos nomga ega
- Ma'lumot turi bilan belgilanadi (matn, raqam, sana va hokazo)
- Qo'shimcha cheklovlarga ega bo'lishi mumkin (masalan, bo'sh(NULL) bo'lmasligi kerak)

**Misol:** customers jadvalidagi ustunlar:
- id (raqamli identifikator)
- ism (matn)
- tugilgan_sana (sana)
- email (matn, takrorlanmas)
- telefon (matn)

### 3. Satrlar (Rows)
Satrlar - jadvalning qatorlari bo'lib, haqiqiy ma'lumotlarni o'z ichiga oladi. Har bir satr:

- Bitta obyekt haqidagi to'liq ma'lumotni o'z ichiga oladi
- Har bir ustunga mos keladigan qiymatga ega
- O'ziga xos identifikatorga ega (odatda)

**Misol:** Mijozlar jadvalidagi satrlar har bir alohida mijoz haqidagi ma'lumotlarni o'z ichiga oladi.

## Jadvalning xususiyatlari

### 1. Tartiblilik
Jadvaldagi ma'lumotlar doimo bir xil tartibda joylashgan. Har bir ustun o'z joyida va ma'lumotlar har doim shu tartibda saqlanadi.

### 2. Izchillik
Jadvalning tuzilmasi (ustunlar soni va turlari) bir xil bo'lib qoladi. Yangi satr qo'shganda, ustunlar soni o'zgarmaydi.

### 3. Unikallik
Har bir satr odatda o'ziga xos identifikatorga ega bo'lib, uni boshqa satrlardan ajratib turadi.

## Jadvalning afzalliklari

### 1. Tashkil etilgan ma'lumotlar
Jadval ma'lumotlarni tizimli ravishda guruhlaydi. Masalan:
- Barcha mijoz ma'lumotlari bir jadvalda
- Barcha mahsulot ma'lumotlari boshqa jadvalda
- Barcha buyurtma ma'lumotlari uchinchi jadvalda

### 2. Tez qidiruv
Jadval tuzilmasi ma'lumotlarni tez qidirish imkonini beradi. Siz ma'lum bir shartga mos keladigan barcha satrlarni osongina topishingiz mumkin.

### 3. Oson yangilash
Biror ma'lumotni o'zgartirish kerak bo'lsa, faqat bitta satrni yangilash kifoya.

### 4. Bog'lanish imkoniyati
Turli jadvallar o'rtasida bog'lanishlar o'rnatish mumkin. Masalan:
- Mijozlar jadvali buyurtmalar jadvali bilan bog'lanishi mumkin
- Mahsulotlar jadvali kategoriyalar jadvali bilan bog'lanishi mumkin

### 5. Ma'lumotlar yaxlitligi
Jadval tizimi ma'lumotlar yaxlitligini (data integrity) ta'minlaydi. Masalan:
- Bir xil mijoz haqida takroriy ma'lumotlarni saqlashning oldini oladi
- Bog'liq ma'lumotlarni avtomatik yangilash imkonini beradi

## Haqiqiy hayotdagi misollar

### 1. Kutubxona tizimi
- **Kitoblar** jadvali - barcha kitoblar haqida ma'lumot
- **A'zolar** jadvali - kutubxona a'zolari haqida ma'lumot
- **Qarz olishlar** jadvali - kitob qarz olish jarayoni haqida ma'lumot

### 2. Onlayn do'kon
- **Mijozlar** jadvali - ro'yxatdan o'tgan mijozlar
- **Mahsulotlar** jadvali - sotiladigan mahsulotlar
- **Buyurtmalar** jadvali - amalga oshirilgan buyurtmalar
- **Buyurtma tafsilotlari** jadvali - har bir buyurtmadagi mahsulotlar

### 3. Maktab tizimi
- **O'quvchilar** jadvali - barcha o'quvchilar
- **O'qituvchilar** jadvali - barcha o'qituvchilar
- **Fanlar** jadvali - o'qitiladigan fanlar
- **Baholar** jadvali - o'quvchilarning baholari

## Muhim tushunchalar

### 1. Asosiy kalit (Primary Key)
Har bir jadvalning eng muhim elementi - bu asosiy kalit. Bu:
- Har bir satrni yagona identifikatsiya qiluvchi ustun
- Hech qachon takrorlanmaydi
- Hech qachon NULL (bo'sh) bo'lishi mumkin emas

### 2. Cheklovlar (Constraints)
Jadvallarda turli cheklovlar qo'llaniladi:
- NOT NULL - ustun bo'sh bo'lishi mumkin emas
- UNIQUE - barcha qiymatlar har xil bo'lishi kerak
- FOREIGN KEY - boshqa jadval bilan bog'lanish
- CHECK - ma'lum shartlarga mos kelish

### 3. Ma'lumotlar normalizatsiyasi
Jadvallarni to'g'ri loyihalash uchun normalizatsiya tamoyillari qo'llaniladi. Bu:
- Ma'lumotlarni mantiqiy guruhlarga ajratish
- Takroriy ma'lumotlarni bartaraf etish
- Ma'lumotlar yaxlitligini ta'minlash

Jadval - ma'lumotlar bazasining asosiy qurilish blokidir. To'g'ri tuzilgan jadval:
- Ma'lumotlarni tashkil qiladi
- Qidiruvni osonlashtiradi
- Yangilanishni soddalashtiradi
- Bog'lanish imkonini beradi
- Ma'lumotlar yaxlitligini ta'minlaydi

Keyingi mavzu: Ma'lumot turlari (Data Types)
