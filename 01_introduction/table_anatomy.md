# Jadval Tuzilmasi

## Kirish
Ma'lumotlar bazasining asosiy tarkibiy qismi **jadval** (table) hisoblanadi. Jadvalni katta elektron jadval shaklida tasavvur qilish mumkin, ammo unda har bir komponent aniq ma'noga ega va tizim tomonidan avtomatik boshqariladi. Jadval odatda bitta mavzu yoki obyekt haqidagi ma'lumotlarni saqlash uchun mo'ljallangan.

## Jadval Tuzilmasi

### Misol Jadval: `mijozlar`

| id  | ism      | shahar    | telefon          |
|-----|----------|-----------|------------------|
| 1   | Azizbek  | Toshkent  | +998 90 1234567  |
| 2   | Madina   | Samarqand | +998 91 7654321  |
| 3   | Bobur    | Buxoro    | +998 93 1112233  |

### Jadval Komponentlari

#### 1. Jadval Nomi (Table Name)
- Har bir jadvalning o'ziga xos nomi bor
- Misol: `mijozlar`
- Nom tanlashda tushunarli va qisqa nomlardan foydalanish tavsiya etiladi

#### 2. Ustunlar (Columns)
Ustun - bu jadvalning vertikal qismi bo'lib, ma'lumotning bir turini ifodalaydi.

**Ustunlar xususiyatlari:**
- Har bir ustun o'ziga xos nomga ega
- Har bir ustun ma'lumotning ma'lum bir turini saqlaydi
- Ustunlar jadvalning tuzilishini (schema) aniqlaydi

**Misol ustunlar:**
- `ism` - mijozlarning ismlari
- `shahar` - yashash joylari
- `telefon` - aloqa raqamlari

#### 3. Satrlar (Rows)
Satr - bu jadvalning gorizontal qismi bo'lib, bitta to'liq yozuvni (record) ifodalaydi.

**Satrlar xususiyatlari:**
- Har bir satr bitta obyekt haqidagi to'liq ma'lumotni o'z ichiga oladi
- Har bir satr o'ziga xos identifikatorga (odatda id) ega
- Satrlar ustunlarga mos keladigan qiymatlarni o'z ichiga oladi

## Jadvalning Afzalliklari

### 1. Tartib va Aniqlik
Har bir ustun aniq ma'noga ega bo'lgani uchun ma'lumotlar tartibli va chalkashmas saqlanadi. Bu ma'lumotlar yaxlitligini ta'minlaydi.

### 2. Qidirish Qulayligi
SQL so'rovlari yordamida ma'lumotlarni tez va oson qidirish mumkin.

**Misol so'rov:**
```sql
SELECT * FROM mijozlar WHERE shahar = 'Toshkent';
```

### 3. Yangilash Qulayligi
Bitta obyektning ma'lumotlarini o'zgartirish uchun faqat bitta satrni yangilash kifoya.

**Misol:**
```sql
UPDATE mijozlar 
SET telefon = '+998 90 9998888' 
WHERE id = 1;
```

### 4. Bog'lanish Imkoniyati
Turli jadvallarni o'zaro bog'lab, murakkab tizimlar yaratish mumkin.

**Misol bog'lanish:**
```sql
-- mijozlar va buyurtmalar jadvallarini bog'lash
SELECT m.ism, b.sana, b.miqdor
FROM mijozlar m
JOIN buyurtmalar b ON m.id = b.mijoz_id;
```

**Jadval Yaratish Misoli**
```sql
CREATE TABLE mijozlar (
    id SERIAL PRIMARY KEY,
    ism VARCHAR(100) NOT NULL,
    shahar VARCHAR(50),
    telefon VARCHAR(20)
);
```
Yaratilgan jadval tuzilmasi:
- `id` - avtomatik o'suvchi asosiy kalit
- `ism` - majburiy to'ldiriladigan matn maydoni
- `shahar` - ixtiyoriy matn maydoni
- `telefon` - telefon raqami uchun matn maydoni

Muhim Tushunchalar
1. Jadvalning Maqsadi
Har bir jadval faqat bitta turdagi obyekt haqida ma'lumot saqlashi kerak. Bu tamoyil bitta jadval - bitta mavzu deb nomlanadi.

2. Ma'lumotlar Yaxlitligi
Jadval tuzilmasi ma'lumotlarning to'g'ri va izchil saqlanishini ta'minlaydi. Har bir ustun uchun belgilangan ma'lumot turi noto'g'ri ma'lumot kiritilishiga yo'l qo'ymaydi.

3. Masshtablanuvchanlik
Yaxshi loyihalangan jadvallar tizimning o'sishi bilan birga yaxshi ishlashda davom etadi.

## Xulosa
Jadval - bu ma'lumotlar bazasining asosiy qurilish bloki bo'lib, sodda tuzilishi bilan birga kuchli ma'lumotlarni boshqarish imkoniyatlarini taqdim etadi. To'g'ri loyihalangan jadvallar samarali va ishonchli ma'lumotlar bazasi tizimining asosi hisoblanadi.

Keyingi mavzu: [Ma'lumot Turlari (Data Types)](https://github.com/akarshiev/database_notes/02_postgresql_basics/data_types.md)
