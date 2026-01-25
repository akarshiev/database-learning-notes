# Jadvalning Tuzilishi

Har qanday ma’lumotlar bazasining asosi **jadval (table)** hisoblanadi.  
Jadvalni oddiy elektron jadval (masalan, Excel yoki Google Sheets) deb tasavvur qilishingiz mumkin. Farqi shundaki, uni kompyuter tizimi boshqaradi va har bir qismi aniq ma’noga ega.

Odatda jadvallar bir mavzuga oid ma’lumotlarni saqlaydi.  
Misol uchun, **“Mijozlar”** jadvalida faqat mijozlar haqidagi ma’lumotlar bo‘ladi.

## Misol: `mijozlar` jadvali

```sql
id |   ism    |   shahar   |     telefon
---|----------|------------|----------------
1  | Azizbek  | Toshkent   | +998 90 1234567
2  | Madina   | Samarqand  | +998 91 7654321
3  | Bobur    | Buxoro     | +998 93 1112233
```

## Jadvalning asosiy qismlari

### 1. Jadval nomi (Table name)
- Jadvalning identifikatori (`mijozlar`)

### 2. Ustunlar (Columns)
- Har bir ustun **bir turdagi ma’lumotni** ifodalaydi
- Misol:
  - `ism` – mijozning ismi
  - `shahar` – yashash joyi
  - `telefon` – aloqa raqami
- Ustunlar jadvalning **tuzilishini** aniqlaydi

### 3. Satrlar yoki Yozuvlar (Rows/Records)
- Har bir satr **bitta obyekt** haqida to‘liq ma’lumotni o‘z ichiga oladi
- Misol: birinchi satrda "Azizbek" nomli mijozning barcha ma’lumotlari bor
- Satrlar – **aniq ma’lumotlar** (qiymatlar) to‘plami

## Jadvalning afzalliklari

1. **Tartiblilik**  
   Har bir ustun o‘z ma’nosiga ega, chalkashlik yo‘q.

2. **Qidirish oson**  
   SQL yordamida tezda ma’lumot topish mumkin:
   ```sql
   SELECT * FROM mijozlar WHERE shahar = 'Toshkent';
   ```

3. **Yangilash qulay**  
   Faqat bir satrni o‘zgartirish kifoya:
   ```sql
   UPDATE mijozlar 
   SET telefon = '+998 90 9998888' 
   WHERE id = 1;
   ```

4. **Bog‘lash imkoniyati**  
   Boshqa jadvallar bilan bog‘lab katta tizimlar yaratish mumkin:
   - `mijozlar` jadvali
   - `buyurtmalar` jadvali
   - `tovarlar` jadvali

## Xulosa

Jadval tuzilmasi sodda, lekin juda kuchli vosita bo‘lib,  
butun ma’lumotlar bazasi tizimi shu printsip asosida ishlaydi.
