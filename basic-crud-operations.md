# INSERT, UPDATE, DELETE va DROP

Ma'lumotlar bazasida asosiy amallardan biri bu yangi yozuv qo'shish (*INSERT*), mavjud yozuvlarni yangilash (*UPDATE*), kerak bo'lmagan ma'lumotlarni o'chirish (*DELETE*) va jadvalni o'chirish (*DROP*). Ushbu qo'llanma bu amallarni qanday to'g'ri bajarishni ko'rsatadi.

---

## Jadval yaratish

Birinchi navbatda ishlash uchun jadval tuzamiz:

```sql
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,    -- Har bir yozuv uchun unikal kalit
    name TEXT NOT NULL,       -- Har doim kiritilishi kerak
    phone VARCHAR(20) UNIQUE, -- Qaytarilmas qayd
    city TEXT DEFAULT 'Toshkent', -- Default qiymat Toshkent
    birth_date DATE,          -- Tug'ilgan sana
    status TEXT DEFAULT 'active' -- Default qiymat
);
```

---

## 1. `INSERT` - Yangi yozuv qo'shish

PostgreSQL ma'lumot bazasiga yangi yozuv/yangi satr kiritishda ishlatiladi.

**Misol: Yangi mijozni qo'shish**

```sql
INSERT INTO customers (name, phone, birth_date)
VALUES ('Akbar', '+998909876543', '1990-12-15');
```

**Natija:**
Jadvalga quyidagi yozuv qo'shiladi:
| id | name   | phone         | city      | birth_date  | status |
|----|--------|---------------|-----------|-------------|--------|
| 1  | Akbar  | +998909876543 | Toshkent  | 1990-12-15  | active |

**Muhim:**
1. Agar `DEFAULT` qiymatlar belgilangan ustun kiritilmasa, sukut bo'yicha qiymatlar avtomatik o'rinlashtiriladi.
   - Misol: `city` va `status` ustunlari.
2. Agar `NOT NULL` bo'lgan ustunda qiymat kiritilmasa, PostgreSQL xato beradi:

```sql
INSERT INTO customers (phone, birth_date)
VALUES ('+998907654321', '1988-03-25');
```

*Natija:* 
```
ERROR: "name" ustuni bo'sh bo'lishi mumkin emas
```

---

## 2. `UPDATE` - Mavjud yozuvni yangilash

Ba'zida ma'lumot bazasidagi yozuvlarni yangilash yoki o'zgartirish talab etiladi.

**Misol: Mijoz shahrini yangilash**

```sql
UPDATE customers
SET city = 'Samarqand'
WHERE id = 1;
```

**Natija:** Shu mijozning `city` ustuni o'zgaradi:
| id | name   | phone         | city       | birth_date  | status |
|----|--------|---------------|------------|-------------|--------|
| 1  | Akbar  | +998909876543 | Samarqand  | 1990-12-15  | active |

**Muhim:**
1. `SET` orqali qaysi ustunni yangilashni va yangi qiymatni ko'rsatamiz.
2. **Har doim `WHERE` shartini qo'shing!** Aks holda, barcha yozuvlar yangilanadi:

```sql
UPDATE customers
SET city = 'Fargona';
```

*Natija:* Hamma mijozlarning `city` qiymati "Fargona" bo'lib qoladi. 

---

## 3. `DELETE` - Yozuvni o'chirish

Ma'lumotlarni bazadan olib tashlash uchun ishlatiladi.

**Misol: Noto'g'ri yozuvni o'chirish**

```sql
DELETE FROM customers
WHERE id = 1;
```

**Natija:** ID 1 bo'lgan mijoz o'chirib tashlanadi.

**Muhim:**
1. Har doim aniq shart (`WHERE`) ko'rsating! Bo'lmasa, hamma yozuvlar o'chib ketadi:

```sql
DELETE FROM customers;
```

*Natija:* Jadvaldagi barcha ma'lumotlar o'chib ketadi.

---

## 4. `DROP TABLE` - Jadvalni o'chirish

Ba'zi hollarda jadval o'zi kerak bo'lmay qoladi. Bunday paytda `DROP TABLE` buyrug'i ishlatiladi.

**Misol: Mijozlar jadvalini o'chirish**

```sql
DROP TABLE customers;
```

**Muhim:**
- Jadvalni o'chirish qaytarib bo'lmaydi.
- E'tiborli bo'ling, jadval bilan birga uning barcha yozuvlari ham bazadan yo'qoladi.

---

## Xavfsizlik uchun maslahatlar

1. **`WHERE` shartini unutmang!**
   - Yangilash yoki o'chirishda faqat kerakli yozuvga taalluqli ekaniga ishonch hosil qiling.
2. **Zaxira bajarib oling.**
   - DROP yoki DELETE amallaridan oldin ma'lumotlaringizni saqlab oling.

--- 

Bu insert, update va delete amallari haqida asosiy tushunchalar va amaliy misollarni ko'rsatdi. Endi bazangizda xavfsiz ishlashga tayyorsiz! 

>O'rganishda davom etamiz.
