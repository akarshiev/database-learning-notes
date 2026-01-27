# So'rovlar Ustida Amallar: SELECT va Ma'lumotlarni Filtrlash

Ma'lumotlar bazasidan kerakli ma'lumotlarni qidirib topish, filtrlash va tartiblash — SQL'ning eng ko'p ishlatiladigan qismidir. Ushbu jarayon odatda **DQL (Data Query Language)** deb ataladi.

## 1. SELECT — Ma'lumotlarni tanlash

### Barcha ustunlarni olish

Barcha ustunlarni ko'rish uchun `*` belgisidan foydalanamiz:

```sql
SELECT * FROM users;

```

### Faqat kerakli ustunlarni tanlash

**Oltin qoida:** Har doim faqat kerakli ustunlarni so'rang. Bu tarmoq trafigini va xotira resurslarini tejaydi.

```sql
SELECT first_name, email FROM users;

```

### AS (Alias) — Taxalluslar

Natijaviy jadvaldagi ustun nomlarini vaqtincha o'zgartirish uchun ishlatiladi:

```sql
SELECT first_name AS ism, email AS elektron_pochta FROM users;

```

---

## 2. Filtrlash (WHERE)

`WHERE` operatori so'rovga shart qo'shish uchun ishlatiladi.

### Mantiqiy operatorlar va IN

* **AND / OR:** Bir nechta shartlarni birlashtirish.
* **IN:** Qiymat berilgan ro'yxat ichida borligini tekshirish.
* **BETWEEN:** Ma'lum bir oraliqdagi qiymatlarni topish.

```sql
-- ID'si 3, 5 yoki 7 bo'lgan faol foydalanuvchilar
SELECT * FROM users 
WHERE is_activated = true AND id IN (3, 5, 7);

-- ID'si 10 dan 20 gacha bo'lganlar
SELECT * FROM users WHERE id BETWEEN 10 AND 20;

```

### LIKE — Qidiruv andozalari

* `%` — Har qanday belgilar ketma-ketligi.
* `_` — Faqat bitta ixtiyoriy belgi.

```sql
-- Ismi 'A' harfi bilan boshlanadiganlar
SELECT * FROM users WHERE first_name LIKE 'A%';

-- Gmail ishlatadigan foydalanuvchilar
SELECT * FROM users WHERE email LIKE '%@gmail.com';

```

---

## 3. NULL Qiymatlar bilan ishlash

Ma'lumotlar bazasida `NULL` "qiymat yo'q" deganini anglatadi. Uni `=` bilan tekshirib bo'lmaydi, buning uchun maxsus operatorlar mavjud:

```sql
-- Email kiritilmagan foydalanuvchilarni topish
SELECT * FROM users WHERE email IS NULL;

-- Email mavjud bo'lganlarni topish
SELECT * FROM users WHERE email IS NOT NULL;

```

---

## 4. Saralash va Sahifalash (Pagination)

### ORDER BY — Tartiblash

* `ASC` — O'sish tartibida (standart).
* `DESC` — Kamayish tartibida.

```sql
-- Eng yangi postlarni birinchi ko'rsatish
SELECT * FROM posts ORDER BY created_at DESC;

```

### LIMIT va OFFSET — Sahifalash

Katta hajmdagi ma'lumotlarni qismlarga bo'lib yuklash uchun ishlatiladi.

```sql
-- 1-sahifa (Dastlabki 10 ta yozuv)
SELECT * FROM users ORDER BY id LIMIT 10 OFFSET 0;

-- 2-sahifa (Keyingi 10 ta yozuv)
SELECT * FROM users ORDER BY id LIMIT 10 OFFSET 10;

```

---

## 5. DISTINCT — Takrorlanmas qiymatlar

Jadvalda bir xil qiymatga ega qatorlar ko'p bo'lsa, ulardan faqat noyoblarini olish uchun ishlatiladi:

```sql
-- Qaysi shaharlardan mijozlarimiz borligini bilish
SELECT DISTINCT city FROM users;

```

---

## Professional maslahatlar

1. **Indexlardan foydalanish:** `WHERE` shartida ko'p ishlatiladigan ustunlarga (masalan, `email`, `username`) indekslar o'rnating. Bu qidiruv tezligini yuzlab barobarga oshiradi.
2. **Wildcard xavfi:** `LIKE '%text%'` ko'rinishidagi qidiruv (boshida foiz belgisi bilan) juda sekin ishlaydi, chunki u bazadagi barcha qatorlarni to'liq o'qib chiqishga majbur bo'ladi.
3. **Pagination xavfsizligi:** `OFFSET` juda katta bo'lib ketsa (masalan, `OFFSET 1000000`), so'rov sekinlashadi. Bunday hollarda "Cursor-based pagination" (ID bo'yicha filtrlash) tavsiya etiladi.

---

## Keyingi mavzu: [GROUP BY va Ilg'or Tahliliy So'rovlar](08-group-by-and-aggregates.md)

**O'rganishda davom etamiz**
