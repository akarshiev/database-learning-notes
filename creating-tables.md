# Oddiy Jadval Yaratish

Jadval yaratish jarayoni oddiy tushunchadan boshlanadi va keyinchalik yanada ishonchli va yaxlit jadvallar yaratishga olib keladi. Keling, uch bosqichni ko'rib chiqamiz:

---

## 1. Oddiy Jadval

Eng sodda shaklida jadval yaratamiz. Bu usulda ustun turlari va cheklovlar (constraints) aniqlanmagan bo'ladi:

```sql
CREATE TABLE customers (
    id,
    name,
    phone,
    city
);
```

**Masala:**
- Ustunlarning tipi aniqlanmaganligi sababli jadval ishonchsiz bo'ladi.
- PostgreSQL har bir ustunni matn (`text`) sifatida qabul qiladi:

```sql
INSERT INTO customers VALUES ('one', 123, NULL, 9999);
```

Bu yozuv ma'lumotlarning noto'g'riligini namoyon etadi. Bunday yondashuv haqiqiy tizimlarda katta xatolarga olib kelishi mumkin.

---

## 2. Yaxshilangan Jadval

Endi har bir ustun uchun aniqlangan ma'lumot turlarini belgilaymiz:

```sql
CREATE TABLE customers (
    id SERIAL,
    name TEXT,
    phone VARCHAR(20),
    city TEXT,
    birth_date DATE
);
```

**Yaxshilangan xususiyatlar:**
- `id` ustuni avtomatik ravishda raqamlanadi (`SERIAL` tiplash).
- `phone` uzunligi cheklangan (`VARCHAR(20)`).
- `birth_date` faqat sana tipidagi ma'lumotlarni saqlaydi.

**Misol yozuv qo'shish:**
```sql
INSERT INTO customers (name, phone, birth_date)
VALUES ('Ali', '+998901112233', '1990-07-15');
```

**Hali mavjud kamchiliklar:**
- Cheklovlar bekor qilingan. Masalan, bir xil telefon kirita olishingiz mumkin.

---

## 3. Cheklovli Jadval

Cheklovlar yordamida jadvalni yanada ishonchli qilamiz:

```sql
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,             -- Har bir yozuv noyob bo'lishi kerak
    name TEXT NOT NULL,                -- Nom majburiy
    phone VARCHAR(20) UNIQUE,          -- Har bir telefon noyob
    city TEXT DEFAULT 'Toshkent',      -- Sukut bo'yicha shahar
    birth_date DATE CHECK (birth_date < CURRENT_DATE), -- Tug'ilgan sana oldin bo'lishi kerak
    status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive'))
);
```

**Yaxshilangan xususiyatlar:**
- `NOT NULL` — `name` ustuni bo'sh bo'lishi mumkin emas.
- `UNIQUE` — bir xil telefon ma'lumoti ikkidan ortiq bo'lishiga yo'l qo'ymaydi.
- `DEFAULT` — shahar sukut bo'yicha `Toshkent` qilib belgilangan.
- `CHECK`:
  * Tug'ilgan sana kelajakdagi sana bo'lishiga ruxsat berilmaydi.
  * `status` faqat `active` yoki `inactive` bo'lishi mumkin.

**Misol yozuv qo'shish:**
```sql
INSERT INTO customers (name, phone, birth_date)
VALUES ('Laylo', '+998901234567', '1985-09-23');
```

Agar noto'g'ri qiymat kiritilsa, PostgreSQL cheklov ishga tushadi:
```sql
INSERT INTO customers (name, phone, birth_date)
VALUES (NULL, '+998907890123', '2032-06-21');
```

*Natija:*
```
ERROR: name bo'sh bo'lishi mumkin emas
ERROR: tugilgan_sana kelajakda bo'lishiga ruxsat yo'q
```

---

## Nima uchun bosqichlar muhim?

| Bosqich | Xususiyatlar | Kamchiliklari |
|---------|-------------|---------------|
| **Oddiy Jadval** | Tez yaratiladi | Ishonchsiz, xatolarga moyil |
| **Yaxshi Jadval** | Ma'lumot turlari qat'iy belgilangan | Hali cheklovlar yo'q |
| **Cheklovli Jadval** | Xavfsiz, ishonchli, tizimli | Dastlabki konfiguratsiya vaqt talab etadi |

Bu jarayon dasturchilarni ham shakllantiradi:
- **Junior:** Faqat ma'lumotni qayta ishlashni o'ylaydi.
- **Middle:** Ma'lumotni nazorat qilishga e'tibor beradi.
- **Senior:** Istalgan bosqichda ma'lumot xavfsizligi va yaxlitligini ta'minlay oladi.

---

Umid qilamki, bu misollar Jadval yaratish bo'yicha ko'nikmalaringizni oshiradi!
