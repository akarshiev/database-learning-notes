## CRUD va Jadval Strukturasi (15 ta vazifa)

Ushbu qismda "Kutubxona boshqaruv tizimi" ssenariysi asosida ishlaymiz.

### Oson daraja

1. **Create:** `authors` nomli jadval yarating. Ustunlari: `id` (serial, PK), `name` (text, not null), `country` (text).
2. **Insert:** `authors` jadvaliga 3 ta turli mamlakatdan bo'lgan yozuvchilarni qo'shing.
3. **Create:** `books` jadvalini yarating. Ustunlari: `id` (serial, PK), `title` (text, not null), `published_year` (int).
4. **Insert:** `books` jadvaliga 5 ta kitob ma'lumotlarini kiriting.
5. **Update:** Barcha kitoblarning nashr yilini agar u `NULL` bo'lsa, 2020 ga o'zgartiring.

### O'rtacha daraja

6. **Alter:** `books` jadvaliga `author_id` ustunini qo'shing va uni `authors(id)` bilan bog'lang (Foreign Key).
7. **Constraint:** `authors` jadvalidagi `name` ustuniga `UNIQUE` cheklovini qo'shing.
8. **Update:** ID raqami 1 va 3 bo'lgan kitoblarning muallifini ID=2 bo'lgan yozuvchiga biriktiring.
9. **Delete:** 1900-yildan oldin nashr etilgan barcha kitoblarni o'chirib tashlang.
10. **Insert:** Bir vaqtning o'zida bitta `INSERT` buyrug'i bilan 3 ta yangi a'zoni (`members` jadvali: `id`, `name`, `join_date`) qo'shing.

### Murakkab daraja

11. **Relationship:** `categories` jadvalini yarating va `books` jadvali bilan "Many-to-Many" bog'liqlik o'rnating (pivot jadval yarating).
12. **Cascade:** `books` jadvalidagi `author_id` tashqi kalitiga `ON DELETE CASCADE` qoidasini qo'shing.
13. **Check:** `books` jadvaliga `published_year` 1000 dan katta va hozirgi yildan kichik bo'lishini tekshiradigan `CHECK` cheklovini qo'shing.
14. **Update Complex:** Ma'lum bir yozuvchining (masalan, ID=5) barcha kitoblarini "Noma'lum" muallifga (ID=1) o'tkazing va eski muallifni o'chiring.
15. **Truncate vs Delete:** Tajriba tariqasida pivot jadvalni `TRUNCATE` qiling va `id` ketma-ketligi (sequence) qanday o'zgarishini kuzating.

---

## Select, Filtrlash va Agregat (15 ta vazifa)

Ushbu qism uchun quyidagi tayyor bazadan foydalaning:

```sql
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(50),
    salary NUMERIC,
    hire_date DATE,
    city VARCHAR(50)
);

INSERT INTO employees (name, department, salary, hire_date, city) VALUES
('Ali', 'IT', 5000, '2020-01-15', 'Toshkent'),
('Vali', 'Sales', 3500, '2021-03-10', 'Samarqand'),
('Guli', 'IT', 6000, '2019-05-20', 'Toshkent'),
('Olim', 'HR', 4000, '2022-01-01', 'Buxoro'),
('Zuhra', 'Sales', 4200, '2020-11-12', 'Toshkent'),
('Anvar', 'IT', 5500, '2023-02-01', 'Samarqand'),
('Dilshod', 'Marketing', 4800, '2021-07-15', 'Toshkent'),
('Sevara', 'Finance', 5200, '2019-11-30', 'Namangan'),
('Javohir', 'IT', 6200, '2018-08-22', 'Toshkent'),
('Maftuna', 'HR', 3800, '2022-03-18', 'Samarqand'),
('Rashid', 'Sales', 4100, '2020-06-25', 'Andijon'),
('Nodira', 'IT', 5800, '2021-09-10', 'Toshkent'),
('Bekzod', 'Marketing', 4500, '2023-01-05', 'Buxoro'),
('Shahnoza', 'Finance', 5300, '2020-04-12', 'Toshkent'),
('Jasur', 'IT', 5100, '2022-07-30', 'Samarqand'),
('Fotima', 'Sales', 3600, '2021-12-05', 'Qarshi'),
('Sanjar', 'IT', 6500, '2017-10-20', 'Toshkent'),
('Malika', 'HR', 4200, '2023-03-15', 'Toshkent'),
('Islom', 'Marketing', 4700, '2020-09-08', 'Samarqand'),
('Kamola', 'Finance', 5400, '2019-12-25', 'Andijon'),
('Sherzod', 'IT', 5900, '2021-05-14', 'Toshkent'),
('Dilobar', 'Sales', 3900, '2022-08-20', 'Buxoro'),
('Farruh', 'IT', 6300, '2018-03-30', 'Namangan'),
('Gulnora', 'Marketing', 4400, '2023-04-22', 'Toshkent'),
('Aziz', 'Finance', 5600, '2019-07-17', 'Samarqand'),
('Madina', 'IT', 5400, '2020-10-11', 'Toshkent'),
('Shoxruh', 'Sales', 3700, '2021-11-19', 'Qarshi'),
('Zarina', 'HR', 4100, '2022-05-28', 'Toshkent'),
('Rustam', 'Marketing', 4900, '2020-02-14', 'Andijon'),
('Nigora', 'Finance', 5700, '2018-12-01', 'Buxoro');
```

### Oson daraja

1. **Select:** Barcha xodimlarning ismi va maoshini (`salary`) chiqaring.
2. **Filtering:** Maoshi 4500 dan yuqori bo'lgan xodimlarni toping.
3. **Sorting:** Xodimlarni ishga kirgan sanasi bo'yicha yangidan eskiga qarab tartiblang.
4. **Distinct:** Kompaniyada qanday bo'limlar (`department`) borligini takrorlanmas holatda ko'ring.
5. **Limit:** Eng ko'p maosh oladigan 3 ta xodimni chiqaring.

### O'rtacha daraja

6. **Like:** Ismi 'A' harfi bilan boshlanadigan xodimlarni toping.
7. **Aggregate:** Kompaniyadagi barcha xodimlarning umumiy oylik xarajatini (`SUM`) hisoblang.
8. **Group By:** Har bir bo'limda nechtadan xodim ishlashini aniqlang.
9. **Between:** 2020 va 2022-yillar oralig'ida ishga kirganlarni filtrlang.
10. **In:** Faqat 'Toshkent' yoki 'Samarqand' shahrida yashaydigan xodimlarni chiqaring.

### Murakkab daraja

11. **Having:** O'rtacha maoshi 4000 dan yuqori bo'lgan bo'limlarni va ularning o'rtacha maoshini chiqaring.
12. **Subquery logic:** Eng yuqori maosh oladigan xodimning ismi va bo'limini chiqaring (Agregat funksiyani `WHERE` ichida ishlating).
13. **Advanced Stats:** Har bir shahar bo'yicha eng past maoshni toping, lekin natijada faqat maoshi 3000 dan yuqori bo'lgan shaharlar chiqsin.
14. **Rollup:** Bo'limlar bo'yicha maoshlar yig'indisini hisoblang va oxirida umumiy kompaniya bo'yicha yig'indini chiqaring.
15. **Case Study:** Xodimlarning maoshiga qarab 'High' (>5000), 'Medium' (3500-5000) va 'Low' (<3500) darajalarini beruvchi so'rov yozing.

---

## Yakuniy nazorat uchun savol

Barcha 30 ta vazifani bajarganingizdan so'ng, ma'lumotlar yaxlitligi (Data Integrity) haqida o'ylab ko'ring:

> Agar biz `customers` jadvalidan mijozni o'chirsak, lekin uning `orders` jadvalidagi buyurtmalari o'chirilmasa, bu bazada qanday muammoni keltirib chiqaradi?

Ushbu vazifalar sizga SQL tilini chuqurroq tushunishga yordam beradi. Har bir so'rovni bajarishda `EXPLAIN` buyrug'ini so'rov boshiga qo'shib ko'rsangiz, PostgreSQL uni qanday rejalashtirayotganini ham ko'rishingiz mumkin.

---

## Tabriklayman!

Siz SQL Basics qo'llanmasining barcha mavzularini tugatdingiz! Endi siz PostgreSQL asoslari bilan yaxshi tanishsiz:
- Ma'lumotlar bazasining tarixi va turlari
- Jadvallar yaratish va boshqarish
- Ma'lumot turlari va cheklovlar
- CRUD operatsiyalari
- SELECT so'rovlari va filtrlash
- GROUP BY va agregat funksiyalar
- Bog'liqliklar va kalitlar

Keyingi qadamlar:
- Qo'llanmani ko'rib chiqing: [PostgreSQL (psql) Cheatsheet](../psql-cheatsheet.md)
- Haqiqiy loyihalarda amaliyot qiling
- Tez orada ilg'or mavzularni o'rganishda davom etamiz (Indexlar, Transactions, Performance tuning)

**O'rganishda davom etamiz!** 💪
