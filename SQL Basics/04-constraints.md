# Cheklovlar (Constraints)

Ma'lumotlar bazasida **Cheklovlar** — bu ustunlarga qo'yiladigan maxsus qoidalardir. Ular bazaga noto'g'ri, mantiqsiz yoki sifatsiz ma'lumotlar kirib qolishining oldini oladi. Buni bazaning "filtri" deb tushunish mumkin.

## Asosiy cheklov turlari

### 1. `NOT NULL` — Bo'sh qolmasin

Ba'zi ma'lumotlar borki, ularsiz satrning ma'nosi qolmaydi. Masalan, ismsiz xodim bo'lishi mumkin emas.

```sql
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    full_name TEXT NOT NULL, -- Ism kiritish majburiy
    salary NUMERIC
);

```

### 2. `UNIQUE` — Takrorlanmasin

Email, pasport seriyasi yoki login kabi ma'lumotlar bazada faqat bir marta uchrashi shart.

```sql
CREATE TABLE users (
    username VARCHAR(50) UNIQUE, -- Ikkinchi bir foydalanuvchi bir xil login ololmaydi
    email VARCHAR(100) UNIQUE
);

```

### 3. `CHECK` — Mantiqiy nazorat

Ma'lumotlar ma'lum bir mantiqiy doirada bo'lishini ta'minlaydi. Masalan, mahsulot narxi manfiy bo'lishi mumkin emas.

```sql
CREATE TABLE products (
    name TEXT,
    price NUMERIC CHECK (price > 0), -- Narx noldan katta bo'lishi shart
    discount NUMERIC CHECK (discount < price) -- Chegirma narxdan kichik bo'lishi shart
);

```

### 4. `PRIMARY KEY` — Asosiy identifikator

Bu har bir jadvalning "rahbari". U ikki narsani kafolatlaydi: ustun `NOT NULL` (bo'sh emas) va `UNIQUE` (takrorlanmas).

```sql
CREATE TABLE books (
    isbn TEXT PRIMARY KEY, -- Kitobning unikal kodi
    title TEXT NOT NULL
);

```

### 5. `DEFAULT` — O'zi yozib qo'yilsa-chi?

Agar foydalanuvchi ma'lumot kiritmasa, baza avtomatik ravishda belgilangan qiymatni qo'yib ketadi.

```sql
CREATE TABLE posts (
    title TEXT,
    status TEXT DEFAULT 'draft', -- Agar aytilmasa, maqola 'qoralama' holatida bo'ladi
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Hozirgi vaqtni o'zi qo'yadi
);

```

### 6. `EXCLUDE` — Murakkab taqiqlar

Asosan vaqt oraliqlari bilan ishlashda qo'llaniladi. Masalan, bir vaqtning o'zida bitta xonaga ikki kishini band qilib (booking) bo'lmasligini ta'minlaydi.

---

## Jadvalning to'liq namunasi

Keling, barcha cheklovlar jamlangan mukammal bir jadvalni ko'ramiz:

```sql
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,                    -- Unikal kalit
    full_name TEXT NOT NULL,                          -- Ism majburiy
    email VARCHAR(100) UNIQUE,                        -- Email takrorlanmas
    birth_date DATE CHECK (birth_date < CURRENT_DATE), -- Kelajakda tug'ilish imkonsiz
    gender VARCHAR(10) CHECK (gender IN ('male', 'female')), -- Faqat shu variantlar
    enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Ro'yxatdan o'tgan vaqti
);

```

---

## Cheklovlar jadvali (Qisqacha)

| Cheklov | Vazifasi |
| --- | --- |
| **PRIMARY KEY** | Har bir qatorni tanituvchi yagona ID |
| **UNIQUE** | Qiymatlar bir xil bo'lib qolmasligi uchun |
| **NOT NULL** | Maydonni bo'sh qoldirmaslik uchun |
| **CHECK** | Qiymatni mantiqan tekshirish (masalan: yosh > 18) |
| **DEFAULT** | Qiymat kiritilmasa, o'rniga qo'yiladigan standart qiymat |

---

## Nima uchun cheklovlarni ishlatishimiz shart?

1. **Backend kodi yengillashadi:** Dasturingizda (masalan, Express'da) har bir narsani tekshirib o'tirmaysiz, bazaning o'zi noto'g'ri ma'lumotni "qaytarib yuboradi".
2. **Ma'lumotlar yaxlitligi:** Bazangizda mantiqsiz (masalan, tug'ilgan kuni kelajakda bo'lgan foydalanuvchilar) ma'lumotlar yig'ilib qolmaydi.
3. **Xavfsizlik:** Bazaga tasodifan yoki ataylab noto'g'ri ma'lumot kiritish qiyinlashadi.

---

---

## Keyingi mavzu: [SQL'da Jadval Yaratish Bosqichlari](05-create-table-stages.md)

**O'rganishda davom etamiz**
