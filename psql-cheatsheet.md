# Fayl nomi taklifi: `psql-cheatsheet.md`

# PostgreSQL (psql) Cheatsheet

## Asosiy psql Buyruqlari

### Ulanish va Chiqish

| Buyruq | Tavsif |
|--------|---------|
| `psql -U username -d database` | Ma'lum database'ga ulanish |
| `\c database_name` | Database o'zgartirish |
| `\q` | psql'dan chiqish |
| `\conninfo` | Hozirgi ulanish ma'lumoti |
| `\password username` | Parol o'zgartirish |

### Umumiy Meta Buyruqlar

| Buyruq | Tavsif |
|--------|---------|
| `\l` | Barcha database'lar ro'yxati |
| `\dt` | Hozirgi database'dagi jadvallar |
| `\dt+` | Jadvallar + qo'shimcha ma'lumot |
| `\d table_name` | Jadval tuzilmasini ko'rish |
| `\d+ table_name` | Batafsil jadval ma'lumoti |
| `\du` | Barcha foydalanuvchilar (rollar) |
| `\dn` | Schema'lar ro'yxati |
| `\df` | Funksiyalar ro'yxati |
| `\dv` | View'lar ro'yxati |
| `\dx` | Kengaytmalar ro'yxati |
| `\dp` | Ruxsatlar (permissions) |
| `\timing` | Vaqtni ko'rsatish yoqish/o'chirish |

### SQL So'rovlar

| Buyruq | Tavsif |
|--------|---------|
| `SELECT version();` | PostgreSQL versiyasi |
| `SELECT current_date;` | Joriy sana |
| `SELECT current_time;` | Joriy vaqt |
| `SELECT current_user;` | Joriy foydalanuvchi |
| `SELECT current_database();` | Joriy database |
| `SELECT inet_server_addr();` | Server IP manzili |
| `SELECT inet_server_port();` | Server port |

### File va Chiqishni Boshqarish

| Buyruq | Tavsif |
|--------|---------|
| `\i filename.sql` | SQL faylni bajarish |
| `\o filename.txt` | Natijani faylga yozish |
| `\o` | Faylga yozishni to'xtatish |
| `\copy table TO 'file.csv' CSV HEADER` | Jadvalni CSV formatida export |
| `\copy table FROM 'file.csv' CSV HEADER` | CSV fayldan import |
| `\echo 'text'` | Matn chiqarish |
| `\! command` | Tashqi buyruqni bajarish |
| `\g` | So'rovni qayta bajarish |
| `\g filename` | Natijani faylga saqlash |
| `\watch [seconds]` | So'rovni takrorlash |

### So'rov Natijalarini Formatlash

| Buyruq | Tavsif |
|--------|---------|
| `\x` | Vertikal/gorizontal ko'rinish |
| `\pset format wrapped` | Natijani o'rab chiqish |
| `\pset border 2` | Jadval chegaralarini o'zgartirish |
| `\pset null '(null)'` | NULL qiymat ko'rinishi |
| `\pset pager` | Pager yoqish/o'chirish |
| `\t` | Faqat ma'lumotlarni ko'rsatish |
| `\a` | Avtomatik tekislash |
| `\H` | HTML format |
| `\T 'table_name'` | Jadval uchun tag qo'shish |

### Yordam va Ma'lumot

| Buyruq | Tavsif |
|--------|---------|
| `\?` | psql buyruqlari yordami |
| `\? options` | psql opsiyalari |
| `\? variables` | psql o'zgaruvchilari |
| `\h` | SQL buyruqlari yordami |
| `\h CREATE TABLE` | Maxsus SQL buyrug'i yordami |
| `\set` | Barcha o'zgaruvchilarni ko'rish |
| `\set AUTOCOMMIT off` | Autocommit o'chirish |
| `\prompt 'text' variable` | Foydalanuvchi kiritishini so'rash |

## Database Yaratish va Boshqarish

```sql
-- Database yaratish
CREATE DATABASE database_name;

-- Database o'chirish
DROP DATABASE database_name;

-- Database'ga ulanish
\c database_name

-- Database yaratish (template bilan)
CREATE DATABASE new_db TEMPLATE template0;

-- Database nomini o'zgartirish
ALTER DATABASE old_name RENAME TO new_name;

-- Database egasini o'zgartirish
ALTER DATABASE database_name OWNER TO new_owner;
```

## Jadval Boshqaruvi

```sql
-- Jadval yaratish
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Jadvalni o'chirish
DROP TABLE table_name;

-- Jadval nomini o'zgartirish
ALTER TABLE old_name RENAME TO new_name;

-- Ustun qo'shish
ALTER TABLE users ADD COLUMN phone VARCHAR(20);

-- Ustun nomini o'zgartirish
ALTER TABLE users RENAME COLUMN phone TO phone_number;

-- Ustun o'chirish
ALTER TABLE users DROP COLUMN phone_number;

-- Jadval ma'lumotini ko'rish
\d users

-- Jadval ma'lumotini batafsil
\d+ users
```

## Ma'lumotlar bilan Ishlash

### CRUD Operatsiyalari

```sql
-- INSERT (Qo'shish)
INSERT INTO users (username, email) 
VALUES ('ali', 'ali@example.com');

-- SELECT (O'qish)
SELECT * FROM users;
SELECT username, email FROM users WHERE id = 1;
SELECT * FROM users ORDER BY created_at DESC;
SELECT * FROM users LIMIT 10;
SELECT * FROM users OFFSET 10 LIMIT 10;

-- UPDATE (Yangilash)
UPDATE users SET email = 'new@example.com' WHERE id = 1;

-- DELETE (O'chirish)
DELETE FROM users WHERE id = 1;

-- TRUNCATE (Barchasini tozalash)
TRUNCATE TABLE users;
```

### JOIN So'rovlari

```sql
-- INNER JOIN
SELECT users.username, posts.title 
FROM users 
INNER JOIN posts ON users.id = posts.user_id;

-- LEFT JOIN
SELECT users.username, COUNT(posts.id) 
FROM users 
LEFT JOIN posts ON users.id = posts.user_id 
GROUP BY users.id;

-- RIGHT JOIN
SELECT posts.title, users.username 
FROM posts 
RIGHT JOIN users ON posts.user_id = users.id;

-- FULL OUTER JOIN
SELECT users.username, posts.title 
FROM users 
FULL OUTER JOIN posts ON users.id = posts.user_id;

-- SELF JOIN
SELECT e1.name AS employee, e2.name AS manager
FROM employees e1
LEFT JOIN employees e2 ON e1.manager_id = e2.id;
```

## Indekslar va Optimizatsiya

```sql
-- Indeks yaratish
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);

-- Unique indeks
CREATE UNIQUE INDEX idx_unique_email ON users(email);

-- Murakkab indeks
CREATE INDEX idx_name_email ON users(username, email);

-- Indeksni o'chirish
DROP INDEX idx_users_email;

-- Indekslarni ko'rish
\di
\di+
```

## Tranzaksiyalar

```sql
-- Tranzaksiya boshlash
BEGIN;
-- yoki
START TRANSACTION;

-- O'zgarishlarni saqlash
COMMIT;

-- Ortga qaytarish
ROLLBACK;

-- Savepoint yaratish
SAVEPOINT my_savepoint;

-- Savepoint'ga qaytish
ROLLBACK TO SAVEPOINT my_savepoint;

-- Savepoint'ni o'chirish
RELEASE SAVEPOINT my_savepoint;
```

## Psql O'zgaruvchilari

```sql
-- O'zgaruvchi yaratish
\set myvar 'value'

-- O'zgaruvchini ishlatish
SELECT * FROM users WHERE username = :'myvar';

-- Psql o'zgaruvchilarini ko'rish
\set
\echo :myvar

-- Muhim o'zgaruvchilar:
-- :DBNAME - joriy database nomi
-- :USER - joriy foydalanuvchi
-- :HOST - server manzili
-- :PORT - server porti
```

## Import/Export

```sql
-- CSV export (psql ichida)
\copy (SELECT * FROM users) TO '/path/to/users.csv' CSV HEADER;

-- CSV import (psql ichida)
\copy users FROM '/path/to/users.csv' CSV HEADER;

-- Terminalda export
pg_dump -U username -d database_name > backup.sql

-- Terminalda import
psql -U username -d database_name < backup.sql

-- Faqat schema export
pg_dump -s -U username -d database_name > schema.sql

-- Faqat ma'lumotlar export
pg_dump -a -U username -d database_name > data.sql
```

## Server Boshqaruvi

```sql
-- Server holati
SELECT pg_is_in_recovery(); -- Replica holatini tekshirish
SELECT pg_postmaster_start_time(); -- Server qachon ishga tushgan
SELECT pg_conf_load_time(); -- Sozlamalar qachon yuklangan

-- Processlarni ko'rish
SELECT * FROM pg_stat_activity;

-- Bog'lanishlarni uzish
SELECT pg_terminate_backend(pid) FROM pg_stat_activity 
WHERE pid <> pg_backend_pid();

-- Cache statistikasi
SELECT * FROM pg_stat_bgwriter;

-- Database hajmi
SELECT pg_database_size('database_name');
SELECT pg_size_pretty(pg_database_size('database_name'));

-- Jadval hajmi
SELECT pg_relation_size('table_name');
SELECT pg_size_pretty(pg_total_relation_size('table_name'));
```

## Foydali SQL Funktsiyalari

```sql
-- String funksiyalari
SELECT CONCAT(first_name, ' ', last_name) AS full_name FROM users;
SELECT UPPER(username) FROM users;
SELECT LOWER(email) FROM users;
SELECT LENGTH(username) FROM users;
SELECT TRIM('  hello  ') AS trimmed;

-- Sana/Vaqt funksiyalari
SELECT CURRENT_DATE;
SELECT CURRENT_TIME;
SELECT CURRENT_TIMESTAMP;
SELECT NOW();
SELECT EXTRACT(YEAR FROM created_at) FROM users;
SELECT AGE('2024-12-31', '2024-01-01');

-- Matematik funksiyalar
SELECT ROUND(123.456, 2); -- 123.46
SELECT CEIL(123.456);     -- 124
SELECT FLOOR(123.456);    -- 123
SELECT ABS(-123);         -- 123
SELECT POWER(2, 3);       -- 8

-- Aggregat funksiyalari
SELECT COUNT(*) FROM users;
SELECT AVG(age) FROM users;
SELECT SUM(salary) FROM employees;
SELECT MAX(created_at) FROM users;
SELECT MIN(created_at) FROM users;
```

## Psql Config

```bash
# .psqlrc fayli (user home papkasida)
# Psql sozlamalari

# Avtomatik kengaytma
\set AUTOCOMMIT off

# Jadval formatlash
\x auto
\pset border 2
\pset null '(null)'

# Prompt sozlamalari
\set PROMPT1 '%[%033[1;32m%]%/%[%033[0m%]%# '
\set PROMPT2 '[more] %# '

# Vaqtni ko'rsatish
\timing

# Alias'lar
\setenv LESS '-iMSx4 -FX'
\set QUIET 1
```

## Qisqa Maslahatlar

1. **Autocommit o'chirish**: `\set AUTOCOMMIT off`
2. **So'rov vaqtini ko'rish**: `\timing`
3. **Vertikal ko'rinish**: `\x`
4. **Pager o'chirish**: `\pset pager off`
5. **SQL faylni bajarish**: `\i script.sql`
6. **Ma'lumotni faylga saqlash**: `\o output.txt`
7. **Cheatsheet ko'rish**: `\?`
8. **SQL yordam**: `\h CREATE TABLE`

## Troubleshooting

```sql
-- Bog'lanish muammolari
SELECT pg_terminate_backend(pid) FROM pg_stat_activity 
WHERE state = 'idle' AND pid <> pg_backend_pid();

-- Lock muammolari
SELECT * FROM pg_locks WHERE NOT granted;

-- Slow query'lar
SELECT * FROM pg_stat_statements ORDER BY total_time DESC LIMIT 10;

-- Table bloat
SELECT schemaname, tablename, n_dead_tup, n_live_tup 
FROM pg_stat_user_tables 
WHERE n_dead_tup > 1000;

-- Index usage
SELECT schemaname, tablename, indexname, idx_scan 
FROM pg_stat_user_indexes 
ORDER BY idx_scan;
```

## Terminal Buyruqlari

```bash
# PostgreSQL servisini boshqarish
sudo service postgresql start
sudo service postgresql stop
sudo service postgresql restart
sudo service postgresql status

# PostgreSQL'ga ulanish
psql -U postgres
psql -U username -d database -h localhost -p 5432

# Backup olish
pg_dump -U username database_name > backup.sql

# Backup'dan tiklash
psql -U username database_name < backup.sql

# Remote server'dan backup
pg_dump -h remote_host -U username database_name | psql -h localhost -U username database_name

# Schema dump
pg_dump -s -U username database_name > schema.sql
```

Bu cheatsheet PostgreSQL va psql bilan ishlashda tez-tez ishlatiladigan buyruqlarni o'z ichiga oladi. Har doim yordam olish uchun `\?` yoki `\h` buyruqlaridan foydalaning!
