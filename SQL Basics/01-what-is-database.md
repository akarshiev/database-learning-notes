# Ma'lumotlar Ombori (Database) Nima?

Ma'lumotlar ombori — bu shunchaki ma'lumot saqlanadigan joy emas, balki ularni tartibli boshqarish tizimidir. Keling, barchasini boshidan ko'rib chiqamiz.

## Tarix: Qog'ozdan raqamli formatga

Dastlab insonlar ma'lumotlarni yodda saqlashgan, keyinchalik esa ularni qog‘ozga tushira boshlashgan. Savdogarlar tovar ro‘yxatlari, soliqchilar esa hisobotlar yuritgan. Bu hozirgi ma'lumotlar omborining eng sodda ko‘rinishi edi. Lekin qog'oz bilan ishlash juda qiyin: oson xato qilinadi, qidirish va yangilash esa juda ko‘p vaqt oladi.

1950-60-yillarga kelib kompyuterlar hayotimizga kirdi va ma'lumotlar raqamli formatga o‘tkazildi. Dastlab har bir dastur ma'lumotni o‘ziga mos shaklda saqlardi (masalan `clients.dat` yoki `orders.json`). Bunday tizimlarda ma'lumotlar ko‘p takrorlanar va ularni boshqarish tushunarsiz bo‘lib qolardi.

IBM 1960-yillarda IMS tizimini yaratdi. Bunda daraxt (tree) va tarmoqli (graph) modellardan foydalanilgan. Biroq, dasturchilar uchun bu tizimlarni boshqarish murakkablik qilar edi, shuning uchun yanada soddaroq yechimga ehtiyoj tug'ildi.

## Relational Database (Bog'langan ma'lumotlar ombori)

1970-yilda Edgar F. Codd inqilobiy g'oya — ma'lumotlarni jadval shaklida saqlashni taklif qildi. Bu yerda har bir jadval ustun va qatorlardan iborat bo'lib, jadvallar o‘rtasidagi bog‘lanish kalitlar (keys) orqali amalga oshiriladi.

**Jadvallarni bog'lashga misol:**

```sql
-- Xodimlar jadvali
CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    full_name VARCHAR(100),
    position VARCHAR(50)
);

-- Bo'limlar jadvali
CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(100)
);

-- Xodimlarni bo'limlarga bog'lash (Many-to-Many bog'lanish misoli)
CREATE TABLE employee_department (
    emp_id INT REFERENCES employees(emp_id),
    dept_id INT REFERENCES departments(dept_id),
    assignment_date DATE
);

```

Ushbu g‘oya asosida bugungi kunda mashhur bo‘lgan Oracle, MySQL va PostgreSQL kabi tizimlar yaratildi.

## NoSQL Database'lar

2000-yillarga kelib internet trafigi va ma'lumotlar hajmi keskin o'sdi. Klassik jadvallar bu bosimga dosh berishi qiyinlashgach, NoSQL (Not only SQL) tizimlari paydo bo'ldi.

### NoSQL turlari va ishlatilish o'rinlari:

1. **Redis (Key-Value):** Ma'lumotlarni xotirada (RAM) saqlaydi, asosan keshlar va sessiyalar uchun ishlatiladi.
2. **MongoDB (Document-oriented):** Ma'lumotlarni JSON/BSON formatida saqlaydi, moslashuvchan strukturaga ega.
3. **Cassandra (Wide-column):** Ulkan hajmdagi va tez yoziladigan ma'lumotlar (masalan, sensorlar) uchun qulay.
4. **Neo4j (Graph):** Ma'lumotlar orasidagi murakkab aloqalarni (ijtimoiy tarmoqlar kabi) boshqarishda tengsiz.

## Bugungi holat va PostgreSQL

Hozirda zamonaviy loyihalar quyidagilardan foydalanadi:

* **SQL:** Aniq va bog'langan ma'lumotlar uchun.
* **NoSQL:** Katta tezlik va masshtab talab qilinganda.
* **Vektor bazalari:** Sun'iy intellekt (AI) va qidiruv tizimlari uchun.

### PostgreSQL o'rnatish va ilk qadam

```bash
# PostgreSQL o'rnatish (Ubuntu)
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo service postgresql start

# Terminal orqali kirish
sudo -u postgres psql

```

**Ilk so'rovlar:**

```sql
-- Oddiy xabar chiqarish
SELECT 'Hello World!';

-- Tizim haqida ma'lumot olish
SELECT version() AS postgres_version,
        now() AS current_time;

```

---

## Keyingi mavzu: [Jadval Anatomiyasi](02-table-anatomy.md)

> **O'rganishda davom etamiz**
