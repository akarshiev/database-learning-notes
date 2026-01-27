# SQL'da Jadval Yaratish Bosqichlari

Jadval yaratish — bu shunchaki kod yozish emas, balki ma'lumotlar arxitekturasini qurishdir. Keling, jadvalni "xomaki" holatdan professional darajagacha qanday o'zgarib borishini ko'rib chiqamiz.

## 1-bosqich: Oddiy (Xomaki) Jadval

Bu bosqichda biz faqat ustun nomlarini aytamiz, xolos. PostgreSQL bunday holatda deyarli hamma narsani `TEXT` deb qabul qiladi.

```sql
CREATE TABLE customers (
    id,
    name,
    phone,
    city
);

```

**Nima uchun bu xavfli?**
Bunday jadvalga xohlagan narsani yozib yuborish mumkin. Masalan, telefon raqami o'rniga "bilmayman" deb yozib ketsa ham, baza "labbay" deb qabul qilaveradi. Bu esa keyinchalik dasturimizda katta xatolarga sabab bo'ladi.

---

## 2-bosqich: Yaxshilangan (Tiplangan) Jadval

Endi biz har bir ustunga qanday turdagi ma'lumot tushishini (Data Types) tushuntiramiz.

```sql
CREATE TABLE customers (
    id SERIAL,            -- Avtomatik o'suvchi raqam
    name TEXT,
    phone VARCHAR(20),    -- Uzunligi cheklangan matn
    city TEXT,
    birth_date DATE       -- Faqat sana
);

```

**Natija:** Endi `birth_date` ustuniga matn yozib bo'lmaydi. Lekin baribir bir xil telefon raqamini ikki marta yozish yoki ismni bo'sh qoldirish kabi mantiqiy xatolar hali ham bo'lishi mumkin.

---

## 3-bosqich: Professional (Cheklovli) Jadval

Haqiqiy loyihalarda ishlatiladigan daraja. Bu yerda biz **Cheklovlar (Constraints)** qalqonini ishlatamiz.

```sql
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,              -- Har bir mijozning unikal pasporti
    name TEXT NOT NULL,                 -- Ismsiz mijoz bo'lishi mumkin emas
    phone VARCHAR(20) UNIQUE,           -- Bitta raqam faqat bir kishida bo'ladi
    city TEXT DEFAULT 'Toshkent',       -- Agar shahar aytilmasa, Toshkent deb oladi
    birth_date DATE CHECK (birth_date < CURRENT_DATE), -- Kelajakda tug'ilib bo'lmaydi
    status TEXT DEFAULT 'active' CHECK (status IN ('active', 'inactive'))
);

```

**Nima uchun bu eng yaxshisi?**

* **Xavfsizlik:** Noto'g'ri ma'lumot bazaga kirmasidanoq "error" berib qaytariladi.
* **Tartib:** `DEFAULT` qiymatlar orqali ma'lumotlar to'liqligi ta'minlanadi.
* **Ishonch:** Backend dasturchi bazadan ma'lumot olayotganda, u yerda ism borligiga 100% amin bo'ladi.

---

## Bosqichlar taqqoslovi

| Daraja | Tavsif | Kimlar ishlatadi? |
| --- | --- | --- |
| **Oddiy** | Tez, lekin tartibsiz | Junior (shoshqaloq) |
| **Yaxshi** | Tiplar aniq, lekin mantiqiy xatolar bor | Middle (o'rganayotgan) |
| **Professional** | To'liq himoyalangan va mantiqiy yaxlit | Senior (arxitektor) |

> **Xulosa:** Jadvalni qanchalik qat'iy qoidalar bilan qursangiz, kelajakda dasturingiz shunchalik barqaror ishlaydi. Bazaning o'zi "filtr" vazifasini o'tasin!

---

---

## Keyingi mavzu: [Ma'lumotlarni Boshqarish: DML va Asosiy Buyruqlar](06-dml-commands.md)

**O'rganishda davom etamiz**
