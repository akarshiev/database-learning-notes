# Cheklovlar (Constraints)

PostgreSQL’da cheklovlar ma’lumotlar bazasining yaxlitligini ta’minlash va noto‘g‘ri ma’lumotlar kiritilishining oldini olish uchun qo‘llaniladi. Ularni ma’lumotlar bazasidagi qoidalar deb tushunish mumkin. Yaxshi o‘rnatilgan cheklovlar natijasida ma’lumot sifati va ishonchliligi oshadi.

---

## Cheklov turlari

### `NOT NULL`
Har bir satrda ma’lum ustun qiymati albatta bo‘lishi kerak. Bo‘sh (NULL) qiymatlarni cheklaydi.
```sql
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    full_name TEXT NOT NULL,
    age INT CHECK (age >= 18)
);
```

### `UNIQUE`
Ustundagi qiymatlarning takrorlanmasligini ta’minlaydi (masalan, email, login nomlari uchun).
```sql
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    email VARCHAR(100) UNIQUE,
    phone_number VARCHAR(15) UNIQUE
);
```

### `CHECK`
Istalgan shart orqali ma’lumotlarni cheklash uchun ishlatiladi. Masalan, ma’lum qiymatlarning manfiy bo‘lishiga yo‘l qo'ymaslik:
```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    product_name TEXT NOT NULL,
    price NUMERIC CHECK (price > 0),
    created_date DATE CHECK (created_date <= CURRENT_DATE)
);
```

### `PRIMARY KEY`
Har bir jadvalda noyob satrni aniqlash uchun ishlatiladi. PRIMARY KEY — UNIQUE va NOT NULL cheklovlarining kombinatsiyasi.
```sql
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    order_date TIMESTAMP NOT NULL,
    total_amount NUMERIC CHECK (total_amount > 0)
);
```

### `DEFAULT`
Agar ustunga qiymat kiritilmasa, sukut bo‘ycha (default) belgilangan qiymat saqlanadi.
```sql
CREATE TABLE accounts (
    id SERIAL PRIMARY KEY,
    status TEXT DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### `EXCLUDE`
Murakkab mos kelmaslik shartlarini qo‘yish imkonini beradi. Masalan, vaqt oralig‘ida bir xil qiymatlar kiritilmasligi.
```sql
CREATE TABLE reservations (
    id SERIAL PRIMARY KEY,
    room_number INT NOT NULL,
    reserved_period TSTZRANGE EXCLUDE USING gist (
        room_number WITH =,
        reserved_period WITH &&
    )
);
```

---

## Jadvalning to‘liq namunasi
Jadvalda bir nechta cheklovlarni qanday ishlatishni ko‘rib chiqamiz:
```sql
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,          -- Unikal kalit
    full_name TEXT NOT NULL,                -- Ism bo‘sh bo‘lmasligi kerak
    email VARCHAR(100) UNIQUE,              -- Email takrorlanmasligi kerak
    birth_date DATE CHECK (birth_date < CURRENT_DATE), -- Tug'ilgan sana kelajakda bo‘lmasligi kerak
    enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Sukutdagi qiymat
);
```

---

## Nima uchun cheklovlar muhim?
1. **Xato kiritilishining oldini oladi:**
   - Tizim noto‘g‘ri yoki yaroqsiz qiymatlarni bazaga qabul qilmaydi.
   - Masalan, manfiy narx yoki bo‘sh username ma’lumotlari.

2. **Dastur soddalashadi:**
   - Qo‘llaniladigan cheklovlar ma’lumotlarni bazaning o‘zida tekshiradi, dastur kodida qo‘shimcha tekshirish talab qilinmaydi.

3. **Yaxlitlik va barqarorlik:**
   - Jadvaldagi ma'lumotlarni izchil va mukammal holatda saqlashni ta’minlaydi.

---

## Cheklov turlari taqqoslanishi

| Cheklov         | Maqsad                                              |
|------------------|----------------------------------------------------|
| `PRIMARY KEY`    | Jadvaldagi noyob satrni aniqlash                   |
| `UNIQUE`         | Qiymatlar takrorlanmasligini ta’minlash            |
| `NOT NULL`       | Maydonning bo‘sh bo‘lmasligini kafolatlash         |
| `CHECK`          | Ma’lum mantiqiy shartlarni qo‘yish                |
| `DEFAULT`        | Sukutdagi qiymatlarni avto-belgilash               |
| `EXCLUDE`        | Murakkab mos kelmaslik shartlarini aniqlash        |

---

## Qo‘shimcha maslahatlar
1. **Har bir jadvalda PRIMARY KEY bo‘lishi kerak.**
2. **CHECK cheklovlaridan foydalaning** murakkab shartlarni himoya qilish uchun.
3. **DEFAULT qiymatlardan foydalaning**, foydalanuvchi qiymat kiritmasa ham.
4. **NOT NULL** asosiy ustunlarga albatta qo‘ying, bo‘sh ma’lumot kirishni oldini oling.

Batafsil ma’lumot: [PostgreSQL Cheklovlar Dokumentatsiyasi](https://www.postgresql.org/docs/current/ddl-constraints.html)
