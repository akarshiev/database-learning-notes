# So'rovlar Ustida Amallar

Bu qismga kirishdan oldin table yaratib olamiz va ularga ma'lumotlar insert qilib olamiz. Bunda biz mockaroo.com saytidan foydalanamiz.

```sql
create table users (
	id INT,
	first_name VARCHAR(50),
	last_name VARCHAR(50),
	username VARCHAR(50),
	email VARCHAR(50),
	is_activated VARCHAR(50)
);

insert into users (id, first_name, last_name, username, email, is_activated) values (1, 'Bail', 'Gaynesford', 'bgaynesford0', 'bgaynesford0@comcast.net', false);
insert into users (id, first_name, last_name, username, email, is_activated) values (2, 'Berkly', 'Staves', 'bstaves1', 'bstaves1@baidu.com', true);
insert into users (id, first_name, last_name, username, email, is_activated) values (3, 'Freida', 'Mumbey', 'fmumbey2', 'fmumbey2@mtv.com', true);
insert into users (id, first_name, last_name, username, email, is_activated) values (4, 'Kala', 'Ouldred', 'kouldred3', 'kouldred3@mysql.com', false);
insert into users (id, first_name, last_name, username, email, is_activated) values (5, 'Susy', 'Goodright', 'sgoodright4', 'sgoodright4@newsvine.com', true);
insert into users (id, first_name, last_name, username, email, is_activated) values (6, 'Carmelle', 'Du Fray', 'cdufray5', 'cdufray5@wordpress.org', true);
insert into users (id, first_name, last_name, username, email, is_activated) values (7, 'Lavinia', 'Varty', 'lvarty6', 'lvarty6@plala.or.jp', false);
insert into users (id, first_name, last_name, username, email, is_activated) values (8, 'Casandra', 'Gulc', 'cgulc7', 'cgulc7@reverbnation.com', false);
insert into users (id, first_name, last_name, username, email, is_activated) values (9, 'Mahala', 'Ferencz', 'mferencz8', 'mferencz8@bbb.org', false);
insert into users (id, first_name, last_name, username, email, is_activated) values (10, 'Helyn', 'Goulden', 'hgoulden9', 'hgoulden9@meetup.com', true);
```

Endi bunga mos posts table yaratib beramiz:

```sql
create table posts (
	id INT,
	user_id INT,
	title VARCHAR(100),
	content TEXT,
	created_at TIMESTAMP,
	is_published BOOLEAN
);

insert into posts (id, user_id, title, content, created_at, is_published) values (1, 1, 'Database Learning', 'This is my first post about databases', '2024-01-15 10:30:00', true);
insert into posts (id, user_id, title, content, created_at, is_published) values (2, 2, 'SQL Basics', 'Understanding SQL queries', '2024-01-16 14:20:00', true);
insert into posts (id, user_id, title, content, created_at, is_published) values (3, 3, 'PostgreSQL Features', 'Advanced features of PostgreSQL', '2024-01-17 09:15:00', false);
insert into posts (id, user_id, title, content, created_at, is_published) values (4, 4, 'Web Development', 'Building modern web applications', '2024-01-18 11:45:00', true);
insert into posts (id, user_id, title, content, created_at, is_published) values (5, 5, 'Data Analysis', 'Using SQL for data analysis', '2024-01-19 16:30:00', true);
insert into posts (id, user_id, title, content, created_at, is_published) values (6, 6, 'Backend Systems', 'Designing scalable backend systems', '2024-01-20 13:10:00', false);
insert into posts (id, user_id, title, content, created_at, is_published) values (7, 7, 'API Design', 'Best practices for API design', '2024-01-21 08:45:00', true);
insert into posts (id, user_id, title, content, created_at, is_published) values (8, 8, 'Cloud Computing', 'Introduction to cloud services', '2024-01-22 12:00:00', true);
insert into posts (id, user_id, title, content, created_at, is_published) values (9, 9, 'Mobile Apps', 'Developing cross-platform apps', '2024-01-23 15:20:00', false);
insert into posts (id, user_id, title, content, created_at, is_published) values (10, 10, 'DevOps Basics', 'Essential DevOps practices', '2024-01-24 17:30:00', true);
```

---

## SELECT So'rovi

### 1. Barcha ma'lumotlarni olish
Barcha foydalanuvchilarning barcha ma'lumotlarini olish uchun `*` (yulduzcha) belgisidan foydalanamiz:

```sql
SELECT * FROM users;
```
Bu "users jadvalidan BARCHA ustunlarni tanla" degani.

### 2. Faqat kerakli ustunlarni tanlash
Agar bizga faqat ism (first_name) va email (email) ustunlari kerak bo'lsa-chi? Kerakli ustunlar nomini vergul bilan ajratib yozamiz:

```sql
SELECT first_name, email FROM users;
```

**Nega kerak?** Tizimda foydalanuvchining 50 ta ma'lumoti (parol heshi, registratsiya sanasi va hokazo) bo'lishi mumkin. Agar sizga faqat ismi kerak bo'lsa, barcha 50 ta ustunni bazadan tortib olish - tarmoq va xotira resurslarini isrof qilish degani. Har doim faqat kerakli ustunlarni so'rang! Bu optimallashtirishning ilk qoidasi.

### 3. AS - Alias
Odatda biror ustunni tushunarliroq qilib ko'rsatish yoki nomini biror boshqa nom bilan almashtirish uchun alias'lar ishlatiladi.

```sql
SELECT first_name AS ism, email AS elektron_pochta FROM users;
```

---

## Filtrlash (WHERE)

Jadvaldagi barcha ma'lumotlar bizga kamdan-kam hollarda kerak bo'ladi. Odatda, biz ma'lum bir shartga mos keladiganlarini qidiramiz. WHERE aynan shu vazifani bajaradi.

### 1. Oddiy taqqoslash
```sql
-- ID'si 10 ga teng bo'lgan foydalanuvchini topish
SELECT first_name, email FROM users WHERE id = 10;

-- Faol foydalanuvchilarni topish
SELECT * FROM users WHERE is_activated = true;
```

### 2. Mantiqiy operatorlar (AND, OR)
```sql
-- Faol va emaili @gmail.com bilan tugaydigan foydalanuvchilar
SELECT * FROM users 
WHERE is_activated = true AND email LIKE '%@gmail.com%';

-- Birinchi ismi 'A' yoki 'B' harfidan boshlanadigan foydalanuvchilar
SELECT * FROM users 
WHERE first_name LIKE 'A%' OR first_name LIKE 'B%';
```

### 3. IN operatori
```sql
-- Belgilangan ID'lari bor foydalanuvchilar
SELECT * FROM users WHERE id IN (1, 3, 5, 7, 9);

-- Belgilangan email domenlaridan biriga ega bo'lganlar
SELECT * FROM users WHERE email LIKE '%@gmail.com%' OR email LIKE '%@yahoo.com%' OR email LIKE '%@outlook.com%';
-- Shu bilan bir xil, lekin qulayroq
SELECT * FROM users WHERE email LIKE ANY (ARRAY['%@gmail.com%', '%@yahoo.com%', '%@outlook.com%']);
```

### 4. BETWEEN operatori
```sql
-- ID'si 3 va 7 oralig'ida bo'lgan foydalanuvchilar
SELECT * FROM users WHERE id BETWEEN 3 AND 7;
```

### 5. LIKE operatori
```sql
-- Ismi 'S' harfidan boshlanadigan foydalanuvchilar
SELECT * FROM users WHERE first_name LIKE 'S%';

-- Emailida 'com' bo'lgan foydalanuvchilar
SELECT * FROM users WHERE email LIKE '%com%';

-- Ismi 5 harfdan iborat bo'lgan foydalanuvchilar
SELECT * FROM users WHERE first_name LIKE '_____';
```

### 6. NOT operatori
```sql
-- Faol bo'lmagan foydalanuvchilar
SELECT * FROM users WHERE NOT is_activated = true;
-- Shu bilan bir xil
SELECT * FROM users WHERE is_activated = false;

-- ID'si 5 ga teng bo'lmagan foydalanuvchilar
SELECT * FROM users WHERE id <> 5;
```

---

## NULL Qiymatlar bilan Ish

Ma'lumotlar bazasida ba'zi ustunlarning qiymati bo'sh bo'lishi mumkin. Bu "qiymat mavjud emas" degani va NULL deb ataladi.

### 1. IS NULL va IS NOT NULL
```sql
-- Email maydoni bo'sh bo'lgan foydalanuvchilarni topish
SELECT * FROM users WHERE email IS NULL;

-- Email maydoni to'ldirilgan foydalanuvchilarni topish
SELECT * FROM users WHERE email IS NOT NULL;
```

### 2. NULL bilan NOT NULL birlashtirish
```sql
-- Faol va emaili bo'sh bo'lmagan foydalanuvchilar
SELECT * FROM users 
WHERE is_activated = true AND email IS NOT NULL;
```

---

## Sahifalash (Pagination)

Jadvalda millionlab yozuv bo'lishi mumkin. Ularning barchasini bir vaqtda ilovaga chiqarish imkonsiz. Biz ma'lumotlarni sahifalarga bo'lib berishimiz kerak.

### 1. LIMIT - Qatorlar sonini cheklash
```sql
-- Faqat birinchi 5 ta foydalanuvchini olish
SELECT * FROM users LIMIT 5;

-- Faqat birinchi 3 ta postni olish
SELECT * FROM posts LIMIT 3;
```

### 2. OFFSET - Qatorlarni o'tkazib yuborish
```sql
-- Birinchi sahifa (1-5 qatorlar)
SELECT * FROM users ORDER BY id LIMIT 5 OFFSET 0;

-- Ikkinchi sahifa (6-10 qatorlar)
SELECT * FROM users ORDER BY id LIMIT 5 OFFSET 5;

-- Uchinchi sahifa (agar ko'proq ma'lumot bo'lsa)
SELECT * FROM users ORDER BY id LIMIT 5 OFFSET 10;
```

### 3. Veb-sayt uchun sahifalash misoli
```sql
-- Blogdagi nashr etilgan postlarning birinchi sahifasini (5 ta post) olish
SELECT * FROM posts 
WHERE is_published = true 
ORDER BY created_at DESC 
LIMIT 5 OFFSET 0;

-- Ikkinchi sahifani olish
SELECT * FROM posts 
WHERE is_published = true 
ORDER BY created_at DESC 
LIMIT 5 OFFSET 5;
```

---

## ORDER BY - Saralash

Ma'lumotlarni ma'lum bir tartibda chiqarish uchun ORDER BY ishlatiladi.

```sql
-- Foydalanuvchilarni ism bo'yicha tartiblash (A-Z)
SELECT * FROM users ORDER BY first_name ASC;

-- Foydalanuvchilarni ID bo'yicha teskari tartibda (kamayish)
SELECT * FROM users ORDER BY id DESC;

-- Postlarni yaratilish vaqti bo'yicha yangidan eski
SELECT * FROM posts ORDER BY created_at DESC;

-- Bir nechta ustun bo'yicha saralash
SELECT * FROM users ORDER BY is_activated DESC, first_name ASC;
```

---

## DISTINCT - Takrorlanmas qiymatlar

Bir xil qiymatlarni olib tashlash uchun DISTINCT ishlatiladi.

```sql
-- Barcha noyob faollik holatlari
SELECT DISTINCT is_activated FROM users;

-- Ismi takrorlanmaydigan foydalanuvchilar
SELECT DISTINCT first_name FROM users;
```

---

## Amaliy Misollar

### 1. Veb-sayt admin paneli uchun
```sql
-- Faol bo'lmagan barcha foydalanuvchilarni topish
SELECT id, first_name, last_name, email, username
FROM users
WHERE is_activated = false
ORDER BY id;

-- Bugun yaratilgan postlarni ko'rish
SELECT * FROM posts 
WHERE DATE(created_at) = CURRENT_DATE
ORDER BY created_at DESC;
```

### 2. Foydalanuvchi profili uchun
```sql
-- Ma'lum bir foydalanuvchining barcha postlari
SELECT p.title, p.content, p.created_at, p.is_published
FROM posts p
WHERE p.user_id = 3
ORDER BY p.created_at DESC;
```

### 3. Statistika uchun
```sql
-- Jami foydalanuvchilar soni
SELECT COUNT(*) as total_users FROM users;

-- Faol foydalanuvchilar soni
SELECT COUNT(*) as active_users FROM users WHERE is_activated = true;

-- Har bir foydalanuvchining postlari soni
SELECT user_id, COUNT(*) as post_count 
FROM posts 
GROUP BY user_id 
ORDER BY post_count DESC;
```

---

## Xulosa

1. **SELECT** - ma'lumotlarni olish uchun asosiy buyruq
2. **WHERE** - ma'lumotlarni filtrlash
3. **LIMIT/OFFSET** - sahifalash
4. **ORDER BY** - saralash
5. **DISTINCT** - takrorlanmas qiymatlar

Har doim faqat kerakli ustunlarni so'rang va kerakli qatorlarni filtrlashni unutmang! Bu nafaqat tezlik, balki resurslarni tejash uchun ham muhim.
