# Ma'lumotlar Ombori (Database) Nima?

## Tarixi

Dastlab insonlar ma'lumotlarni yodda saqlashgan, keyinchalik esa ularni qog‘ozga yozishni boshlab yuborishgan. Savdogarlar tovar ro‘yxatlari, soliqchilar esa hisobotlar yuritgan. Bu biz hozirgi ma'lumotlar omborining eng oddiy boshlang‘ich shakli edi. Lekin bularni boshqarish murakkab edi, oson xatolar yuz berar, qidirish va yangilash juda ko‘p vaqt olardi.

1950-60-yillarga kelib kompyuterlar paydo bo‘ldi va ma'lumotlar qog‘ozdan raqamli formatga o‘tkazildi. Har bir dastur ma'lumotni o‘ziga mos shaklda saqlardi, masalan `clients.dat` yoki `orders.json`. Ammo bunday tizimlarda ma'lumotni boshqarish va ularga ishlov berish qiyin edi — ma'lumotlar ko‘p takrorlanar va ulardan foydalanish tushunarsiz bo‘lib qolardi.

IBM 1960-yillarda IMS tizimini yaratdi. Bunda daraxt (tree) va tarmoqli (graph) kabi modeldan foydalanilgan edi. Lekin dasturchilar uchun ularni boshqarish juda murakkab edi, shuning uchun yanada soddaroq yechim talab qilindi.

## Relational Database'ning paydo bo‘lishi

1970-yilda Edgar F. Codd ma'lumotlarni jadval shaklida saqlashni taklif qildi. Bu yerda har bir jadval ustunlar va qatordan iborat edi, jadval o‘rtasidagi bog‘lanish esa kalitlar orqali amalga oshirildi.

**Misol:** `employees` va `departments` jadvallari:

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
    dept_name VARCHAR(100),
    manager_id INT
);

-- Xodimlarni bo'limga bog'lash
CREATE TABLE employee_department (
    emp_id INT REFERENCES employees(emp_id),
    dept_id INT REFERENCES departments(dept_id),
    assignment_date DATE
);
```

Bu g‘oya asosida Oracle, MySQL, PostgreSQL kabi aloqador ma'lumotlar omborlari yaratildi.

## NoSQL Database'lar

2000-yillarda Internet va ma'lumot hajmi tez rivojlana boshladi. Shu sababli NoSQL (Not only SQL) tizimlari yaratilgan bo‘lib, ular katta ma'lumotlar oqimini boshqarishda samarali yechim sifatida paydo bo‘ldi.

### NoSQL turlari va ularning qo‘llanilishi

1. **Redis** – Tezkor keshlash uchun ishlatiladi.

```javascript
// Redis: Foydalanuvchi sessiyasi
SET session:5678:data '{"user": "jane_doe", "login_time": "2026-01-27"}'
EXPIRE session:5678:data 7200  // 2 soat
```

2. **MongoDB** – Hujjat formatidagi ma'lumotlarni saqlaydi.

```javascript
// MongoDB: Mahsulot ma'lumotlari
db.products.insertOne({
    name: "Laptop",
    brand: "TechCorp",
    price: 999.99,
    created_at: new Date(),
    description: "Powerful laptop for professionals."
});
```

3. **Cassandra** – Sensor ma'lumotlari uchun juda moslashgan.

```sql
-- Cassandra: Ob-havo ma'lumotlari
CREATE TABLE weather_data (
    station_id uuid,
    recorded_time timestamp,
    temperature float,
    wind_speed float,
    PRIMARY KEY (station_id, recorded_time)
);
```

4. **Neo4j** – Aloqalarni va graf tizimlarini boshqaradi.

```cypher
// Neo4j misoli: Film va aktyorlar
CREATE (actor:Person {name: 'Emma', role: 'Actor'})
CREATE (movie:Movie {title: 'Mystery Night'})
CREATE (actor)-[:ACTED_IN]->(movie)
```

## Bugungi kunda database'lar

Zamonaviy tashkilotlar quyidagicha usullardan foydalanadi:
- SQL — qat'iy, bog‘langan ma'lumotlar uchun.
- NoSQL — katta tezlik va hajm uchun.
- Vektor bazalari — sun'iy intellekt va semantik qidiruvlar uchun.

## PostgreSQL o'rnatish

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo service postgresql start
sudo -u postgres psql
```

## PostgreSQL bilan birinchi dastur

```sql
-- Salom, Dunyo!
SELECT 'Hello, World!';

-- Umumiy JavaScript kursi haqida hisobotni chiqarish
SELECT 'JavaScript Course' AS course_name, 
       version() AS version_used, 
       current_timestamp AS current_date;
```
