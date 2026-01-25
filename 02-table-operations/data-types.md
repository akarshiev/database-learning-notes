# Ma’lumot Turlari (Data Types)

Har bir ustun (column) faqat ma’lum bir turdagi ma’lumotni saqlaydi.  
To‘g‘ri ma’lumot turini tanlash nafaqat texnik, balki butun tizimning muvaffaqiyati uchun muhim qarordir.

## 1. Matn Turlari (Text Types)

So‘zlar, ism-shariflar, manzillar, tavsiflar kabi matnli ma’lumotlar uchun ishlatiladi.

| Tur           | Tavsif                                                                 |
|---------------|------------------------------------------------------------------------|
| `CHAR(n)`     | Belgilar soni qat’iy belgilangan (masalan, `CHAR(10)` – har doim 10 belgi) |
| `VARCHAR(n)`  | Belgilar soni cheklangan, lekin o‘zgaruvchan uzunlikda (`VARCHAR(255)` kabi) |
| `TEXT`        | Har qanday uzunlikdagi matnni saqlaydi (eng ko‘p ishlatiladi) |

### Qachon qaysi tur ishlatiladi?

```sql
-- Qisqa va aniq maydonlar uchun
kod CHAR(10)         -- masalan: "ABC123XYZ"
email VARCHAR(100)   -- elektron pochta manzili

-- Uzun matnlar uchun
tavsif TEXT          -- mahsulot tavsifi
izoh TEXT            -- foydalanuvchi izohi
```

> **Eslatma:** PostgreSQL-da `TEXT` turi deyarli cheklanmagan uzunlikni qo‘llab-quvvatlaydi.

## 2. Raqamli Turlar (Numeric Types)

Raqamlar bilan ishlash – har qanday tizimning asosi.

| Tur                   | Tavsif                                                                 |
|-----------------------|------------------------------------------------------------------------|
| `INTEGER` yoki `INT`  | Butun sonlar uchun (masalan: 5, 123, -7)                              |
| `BIGINT`              | Juda katta butun sonlar (9 trilliongacha)                             |
| `SMALLINT`            | Kichik sonlar uchun (xotira tejash kerak bo‘lganda)                   |
| `NUMERIC(p, s)`       | Aniq kasr sonlar. `NUMERIC(10,2)` – 10 ta raqamdan 2 tasi kasrdan keyin |
| `REAL`, `DOUBLE`      | O‘nli (float) sonlar (ilmiy hisoblarda ishlatiladi)                   |

### Misol:

```sql
-- Butun sonlar
yosh INTEGER           -- masalan: 25
miqdor INT             -- masalan: 100

-- Kasr sonlar
narx NUMERIC(10, 2)    -- masalan: 15000.50 (o'n ming besh yuz)
foiz REAL              -- masalan: 15.75
```

> **Muhim:** Moliyaviy hisob-kitoblar uchun har doim `NUMERIC` turini ishlating, chunki `FLOAT` aniqlikni yo‘qotishi mumkin.

## 3. Sana/Vaqt Turlari (Date/Time Types)

Vaqt – eng ko‘p ishlatiladigan, lekin chalkashib ketish oson bo‘lgan ma’lumot turi.

| Tur              | Tavsif                                                |
|------------------|-------------------------------------------------------|
| `DATE`           | Faqat sana (`2025-11-01`)                             |
| `TIME`           | Faqat vaqt (`14:30:00`)                               |
| `TIMESTAMP`      | Sana va vaqt (`2025-11-01 14:30:00`)                  |
| `TIMESTAMPTZ`    | Sana, vaqt va **vaqt zonasi** (`2025-11-01T14:30:00+05:00`) |
| `INTERVAL`       | Vaqt oralig‘i (`3 days`, `2 hours`)                   |

### Misollar:

```sql
tugilgan_sana DATE                -- '2000-01-15'
kelish_vaqti TIMESTAMP            -- '2025-11-01 14:30:00'
yaratilgan_vaqt TIMESTAMPTZ       -- '2025-11-01T14:30:00+05:00'
muddati INTERVAL                  -- '30 days'
```

## 4. Boshqa Turlar (Other Types)

PostgreSQL ko‘plab maxsus turlarni ham qo‘llab-quvvatlaydi:

| Tur        | Tavsif                                                              |
|------------|---------------------------------------------------------------------|
| `BOOLEAN`  | `TRUE` yoki `FALSE` (ha/yo‘q)                                        |
| `UUID`     | Unikal identifikator (foydalanuvchi ID)                              |
| `JSON`     | JSON formatidagi ma’lumotlar (web API lar uchun)                     |
| `ARRAY`    | Bir ustunda bir nechta qiymatlar                                     |
| `BYTEA`    | Rasm, fayl kabi ikkilik (binary) ma’lumotlar                         |
| `ENUM`     | Cheklangan qiymatlar to‘plami (`'erkak'`, `'ayol'`)                  |

### Misol:

```sql
-- Mijozlar jadvali
CREATE TABLE mijozlar (
    id UUID PRIMARY KEY,
    ism VARCHAR(100),
    jins ENUM('erkak', 'ayol'),
    aktiv BOOLEAN DEFAULT TRUE,
    qoshimcha JSONB,
    telefonlar TEXT[]  -- ARRAY turi
);
```

## Nima uchun ma'lumot turi muhim?

1. **Aniqlik** – noto‘g‘ri tur noto‘g‘ri natijalar beradi
   ```sql
   -- Xato: matn bilan raqamni solishtirish
   WHERE yosh = '25'  -- '25' (matn) ≠ 25 (raqam)
   ```

2. **Tezlik** – PostgreSQL turga qarab ma’lumotni optimallashtiradi

3. **Xotira samaradorligi** – kerakli joyda kichikroq tur ishlatish
   ```sql
   yosh SMALLINT  -- 1-100 oralig‘idagi yoshlar uchun (2 bayt)
   yosh INTEGER   -- 4 bayt (keraksiz joy egallaydi)
   ```

4. **Moslik** – boshqa dasturlar bilan integratsiyada xatolarni kamaytiradi

---

> **Batafsil ma’lumot:** [PostgreSQL rasmiy hujjatlari](https://www.postgresql.org/docs/14/datatype.html)

**Keyingi mavzu:** [Constraints (Cheklovlar)](https://github.com/akarshiev/database-learning-notes/02-table-operations/constraints.md)
