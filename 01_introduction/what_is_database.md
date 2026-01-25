# Ma’lumotlar Bazasi: Tushuncha va Tarix

**Ma’lumotlar bazasi** – bu ma’lumotlarni tizimli tarzda saqlash, boshqarish va qidirish imkonini beruvchi tizimdir. Bugungi kunda har qanday dasturiy ta’minot (veb-sayt, mobil ilova, bank tizimi) ma’lumotlar bazasisiz ishlay olmaydi.

## Tarixiy rivojlanish

### 1. Qo‘lda boshqarish davri
Insoniyat ma’lumotlarni avval yoddan, keyin qog‘ozda saqlagan. Savdogarlar mahsulotlar ro‘yxatini, soliqchilar to‘lov qaydlarni qo‘lda yuritgan. Bu eng sodda ma’lumotlar bazasi edi, lekin kamchiliklari ko‘p edi:

- Qidirish juda ko‘p vaqt olardi
- Xatolar tez-tez sodir bo‘lardi
- Yangilash uchun hamma narsani qaytadan yozish kerak bo‘lardi

**Misol**: Agar sizda 1000 ta mijoz ro‘yxati qog‘ozda bo‘lsa, "Ali"ni topish uchun barcha sahifalarni ko‘zdan kechirish kerak bo‘lardi.

### 2. Fayllar davri
Kompyuterlar paydo bo‘lgach, ma’lumotlar raqamli fayllarga ko‘chirildi. Lekin har bir dastur o‘z formatida ishlardi:

```python
# Foydalanuvchilar haqida ma'lumotlar alohida faylda
# users.txt fayli:
Ali, 25, Toshkent
Vali, 30, Samarqand

# Buyurtmalar haqida ma'lumotlar boshqa faylda
# orders.txt fayli:
001, Ali, iPhone
002, Vali, Laptop
```

**Muammo**: Agar `users.txt`dagi "Ali"ning yoshi o‘zgarsa, `orders.txt`dagi ma'lumotlar avvalgicha qolardi. Ma'lumotlar takrorlanardi va mos kelmasdi.

### 3. Daraxt va tarmoq modellari
1960-yillarda IBM kompaniyasi IMS (Information Management System) tizimini yaratdi. Unda ma’lumotlar ota-ona va farzandlar o‘rtasidagi munosabatlar shaklida (daraxt modeli) saqlanardi.

**Misol**: Kompaniya tashkilot tuzilmasi:
```
Kompaniya
├── Marketing bo‘limi
│   ├── Ali
│   └── Vali
└── IT bo‘limi
    ├── Sitora
    └── Farruh
```

**Kamchiligi**: Har bir ma'lumot o‘ziga xos tuzilishga ega bo‘lgani uchun dasturchilar ko‘p kod yozishlari kerak edi.

## Relational (Aloqaviy) Modelning inqilobi

1970-yilda Edgar F. Codd ma'lumotlarni **jadval shaklida** saqlash g‘oyasini taklif qildi. Bu o‘sha paytda haqiqiy inqilob edi.

### Relational bazaning asosiy tushunchalari:

1. **Jadval (Table)** – bir xil tuzilishdagi ma'lumotlar to‘plami
2. **Ustun (Column)** – ma'lumot turi (masalan: ism, yosh, shahar)
3. **Qator (Row)** – bitta yozuv (record)
4. **Kalit (Key)** – jadvallar o‘rtasidagi bog‘lanish

**Misol**: Maktab o‘quvchilari bazasi

```sql
-- O'quvchilar jadvali
CREATE TABLE students (
    student_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    birth_date DATE
);

-- Fanlar jadvali
CREATE TABLE subjects (
    subject_id INT PRIMARY KEY,
    subject_name VARCHAR(100)
);

-- Baholar jadvali (bog'lovchi jadval)
CREATE TABLE grades (
    grade_id INT PRIMARY KEY,
    student_id INT,
    subject_id INT,
    grade INT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id)
);
```

Bu modelning afzalliklari:
- Ma'lumotlarni takrorlash oldini oladi
- Qidirish va saralash oson
- Ma'lumotlar izchilligini kafolatlaydi

### Mashhur Relational ma'lumotlar bazalari:
- **PostgreSQL** – bepul, kuchli va ishonchli
- **MySQL** – eng keng tarqalgan, veb-dasturlar uchun
- **SQLite** – yengil, mobil ilovalar uchun
- **Oracle** – yirik korporatsiyalar uchun
- **Microsoft SQL Server** – Windows muhiti uchun

## NoSQL: Zamonaviy ehtiyojlarga javob

Internetning rivojlanishi bilan ma'lumotlar hajmi oshdi. Relational bazalar ba'zi vaziyatlarda cheklovlarga ega bo‘la boshladi. Shuning uchun NoSQL (Not Only SQL) tizimlari paydo bo‘ldi.

### NoSQL turlari va ularning qo'llanilishi:

**1. Document Database (MongoDB)**
JSON formatida ma'lumot saqlaydi, moslashuvchan tuzilishga ega.

```javascript
// MongoDB'da ma'lumot qo'shish misoli
db.users.insertOne({
    name: "Ali",
    age: 25,
    address: {
        city: "Toshkent",
        street: "Navoiy"
    },
    hobbies: ["kitob", "futbol"]
})
```

**2. Key-Value Store (Redis)**
Kalit-qiymat juftligida saqlaydi, juda tez.

```python
import redis

r = redis.Redis()
r.set('user:1:name', 'Ali')  # Saqlash
name = r.get('user:1:name')  # Olish
```

**3. Wide-Column Store (Cassandra)**
Katta hajmdagi ma'lumotlar uchun, masalan: sensor ma'lumotlari, log fayllari.

**4. Graph Database (Neo4j)**
Bog'lanishlarni tahlil qilish uchun, masalan: ijtimoiy tarmoqlar.

## Vektor Bazalar: AI davri

Sun'iy intellekt rivojlanishi bilan yangi turdagi ma'lumotlar bazasi paydo bo‘ldi – vektor bazalar. Ular ma'noni tushunishga qodir.

**Misol**: Agar siz "avtomobil" haqida so‘rasangiz, vektor baza quyidagilarni ham taklif qilishi mumkin:
- transport vositasi
- mashina
- yengil avtomobil

Bu tizimlar ma'lumotlarni raqamli vektorlar shaklida saqlaydi va ular o'rtasidagi masofani hisoblaydi.

**Qo'llanilishi**:
- AI chatbotlar (ChatGPT)
- Tavsiya tizimlari (YouTube, Netflix)
- Rasmlarni qidirish

## Hozirgi amaliyot

Zamonaviy kompaniyalar turli bazalarni birgalikda ishlatadi:

**Bank tizimi misolida**:
- PostgreSQL – mijozlar hisoblari, tranzaksiyalar
- Redis – kirish seanslari, keshlash
- Elasticsearch – tranzaksiyalarni qidirish

**E-ticaret sayti**:
- MySQL – mahsulotlar, buyurtmalar
- MongoDB – foydalanuvchi profillari
- Redis – savatcha ma'lumotlari

---

# PostgreSQL O'rnatish va Ishlatish

## Ubuntu'da o'rnatish

PostgreSQL – bepul va ochiq manbali relational ma'lumotlar bazasi.

### 1. O'rnatish
```bash
# Paketlar ro'yxatini yangilash
sudo apt update

# PostgreSQL va qo'shimcha modullarni o'rnatish
sudo apt install postgresql postgresql-contrib
```

### 2. Xizmatni boshqarish
```bash
# PostgreSQL xizmatini ishga tushirish
sudo service postgresql start

# Holatini tekshirish
sudo service postgresql status

# To'xtatish (agar kerak bo'lsa)
sudo service postgresql stop
```

### 3. PostgreSQL'ga ulanish
```bash
# Postgres foydalanuvchisi sifatiga o'tish
sudo su - postgres

# psql dasturini ishga tushirish
psql
```

Yoki bitta buyruq bilan:
```bash
sudo -u postgres psql
```

## Foydali buyruqlar

```sql
-- Barcha bazalarni ko'rish
\l

-- Jadval strukturasini ko'rish
\d table_name

-- Vaqtni ko'rish
SELECT NOW();

-- Foydalanuvchi yaratish
CREATE USER user_name WITH PASSWORD 'password';

-- Ruxsat berish
GRANT ALL PRIVILEGES ON DATABASE db_name TO user_name;

-- Psql'dan chiqish
\q
```

## Xatoliklarni tuzatish uchun maslahatlar

1. **Parol muammosi**: Agar parol bilan kirishda muammo bo'lsa:
```bash
sudo -u postgres psql
ALTER USER postgres PASSWORD 'yangi_parol';
```

2. **Port band**: Agar 5433-port band bo'lsa:
```bash
sudo service postgresql restart
```

3. **Bazani o'chirish**:
```sql
DROP DATABASE database_name;
```

---

## Keyingi qadamlar

PostgreSQL'ni o'rganganingizdan so'ng quyidagilarni o'rganishingiz mumkin:

1. **Indekslar** – qidirishni tezlashtirish
2. **Tranzaksiyalar** – ma'lumotlar izchilligi
3. **View'lar** – murakkab so'rovlarni soddalashtirish
4. **Protseduralar** – ma'lumotlar bazasida dasturlash

Ma'lumotlar bazalari – dasturlashning muhim qismi. Har bir yaxshi dasturchi ma'lumotlar bazalari bilan ishlashni bilishi kerak. PostgreSQL esa boshlang'ich uchun ajoyib tanlov!
