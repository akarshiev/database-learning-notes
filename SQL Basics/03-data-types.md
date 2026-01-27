# Ma'lumot Turlari (Data Types)

Jadval yaratishdan oldin har bir ustun qanday ma'lumot saqlashini belgilab olishimiz shart. To'g'ri ma'lumot turini tanlash — bu bazaning poydevorini to'g'ri qo'yish demakdir.

### Nima uchun bu muhim?

* **Aniqlik:** Matematik amallar faqat raqamli turlarda to'g'ri ishlaydi.
* **Tezlik:** PostgreSQL ma'lumot turiga qarab qidiruvni optimallashtiradi.
* **Xotira:** Kerak bo'lmagan joyda katta tiplarni ishlatmaslik bazani yengil qiladi.

---

## 1. Matnli Ma'lumotlar (String Types)

| Tur | Tavsif | Misol | Qachon ishlatiladi? |
| --- | --- | --- | --- |
| **CHAR(n)** | Uzunligi o'zgarmas matn. | `CHAR(3)` -> 'UZB' | Davlat kodlari, valyuta belgilari |
| **VARCHAR(n)** | Uzunligi o'zgaruvchan matn. | `VARCHAR(100)` | Ism, email, manzil |
| **TEXT** | Cheksiz uzunlikdagi matn. | Butun bir maqola | Blog postlar, izohlar |

> **Farqi:** `CHAR` belgilangan joyni to'ldirish uchun bo'shliq qo'shib beradi. `VARCHAR` esa faqat yozilgan matn hajmini oladi. PostgreSQL'da ko'pincha `TEXT` ishlatish tavsiya etiladi.

---

## 2. Raqamli Ma'lumotlar (Numeric Types)

| Tur | Tavsif | Diapazon | Ishlatilishi |
| --- | --- | --- | --- |
| **SMALLINT** | Kichik butun sonlar. | -32,768 dan +32,767 | Reyting (1-5), yosh |
| **INTEGER** | Oddiy butun sonlar. | +- 2.1 milliard | ID raqamlar, miqdorlar |
| **BIGINT** | Ulkan butun sonlar. | +- 9 kvintillion | Global tranzaksiyalar |
| **NUMERIC(p,s)** | O'ta aniq o'nlik sonlar. | Ixtiyoriy | Pul va moliya (masalan: 99.99) |
| **REAL** | Taxminiy o'nlik sonlar. | 6 xonali aniqlik | Ilmiy statistikalar |

---

## 3. Vaqt va Sana (Date/Time Types)

| Tur | Tavsif | Formati |
| --- | --- | --- |
| **DATE** | Faqat sana. | `YYYY-MM-DD` |
| **TIME** | Faqat vaqt. | `HH:MM:SS` |
| **TIMESTAMP** | Sana va vaqt birgalikda. | `2026-01-27 18:00:00` |
| **TIMESTAMPTZ** | Vaqt zonasi bilan birga. | `... +05:00` |
| **INTERVAL** | Vaqt oralig'i. | '1 day', '2 hours' |

> **Oltin qoida:** Xalqaro loyihalarda doimo `TIMESTAMPTZ` ishlating. Bu foydalanuvchining qaysi davlatda ekaniga qarab vaqtni to'g'ri ko'rsatadi.

---

## 4. Maxsus Ma'lumot Turlari

* **BOOLEAN:** Faqat `TRUE` yoki `FALSE`. (Masalan: `is_active`)
* **UUID:** Takrorlanmas universal ID. (Masalan: `a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11`)
* **JSON / JSONB:** Strukturaviy ma'lumotlar uchun. `JSONB` tezroq va samaraliroq.
* **ARRAY:** Bir ustunda bir nechta qiymat saqlash (masalan: `{tag1, tag2}`).
* **BYTEA:** Rasm yoki fayllarni binary (ikkilik) kodda saqlash.

---

## Ma'lumot turini tanlash bo'yicha maslahatlar

1. **Moliya (Pul) bilan ishlaganda:** Hech qachon `REAL` yoki `FLOAT` ishlatmang, doimo `NUMERIC` tanlang. Aks holda tiyinlarda xatolik kelib chiqadi.
2. **ID tanlashda:** Agar loyiha juda katta bo'lmasa `SERIAL` (Integer), juda katta bo'lsa `BIGSERIAL` yoki `UUID` ishlating.
3. **Telefon raqam:** Raqam bo'lishiga qaramay, telefon raqamni `VARCHAR`da saqlang. Chunki u matematik amallarda qatnashmaydi va boshida `+` belgisi bo'lishi mumkin.

---

## Keyingi mavzu: [Cheklovlar (Constraints)](04-constraints.md)

**O'rganishda davom etamiz**
