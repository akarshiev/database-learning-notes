# Bog'liqliklar va Kalitlar (Relationships & Keys)

Relatsion ma'lumotlar bazalarining (RDBMS) asosiy kuchi — jadvallar o'rtasida munosabatlar o'rnata olishidadir. Bu munosabatlar kalitlar yordamida boshqariladi.

## 1. Bog'liqlik Turlari

### Bir-birga (One-to-One)

Har bir yozuv ikkinchi jadvaldagi faqat bitta yozuv bilan bog'lanadi. Odatda xavfsizlik yoki ma'lumotlarni mantiqiy ajratish uchun ishlatiladi.

* **Misol:** Foydalanuvchi va uning maxfiy profili.

```sql
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL
);

CREATE TABLE user_profiles (
    profile_id SERIAL PRIMARY KEY,
    user_id INT UNIQUE NOT NULL, -- UNIQUE bo'lishi shart!
    bio TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

```

### Bir-ko'pga (One-to-Many)

Eng ko'p uchraydigan tur. Birinchi jadvaldagi bitta yozuv ikkinchi jadvaldagi ko'plab yozuvlarga ega bo'lishi mumkin.

* **Misol:** Bitta muallif — ko'plab maqolalar.

```sql
CREATE TABLE authors (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    author_id INT REFERENCES authors(id) -- Bir muallifga ko'p postlar
);

```

### Ko'p-ko'pga (Many-to-Many)

Ikkala tomondan ham bir nechta bog'liqlik mavjud bo'lgan holat. Buning uchun uchinchi — **Pivot (bog'lovchi)** jadvaldan foydalaniladi.

* **Misol:** Talabalar va Kurslar.

```sql
CREATE TABLE student_courses (
    student_id INT REFERENCES students(student_id),
    course_id INT REFERENCES courses(course_id),
    PRIMARY KEY (student_id, course_id) -- Murakkab kalit
);

```

---

## 2. Kalitlar (Keys)

### PRIMARY KEY (Asosiy Kalit)

Jadvaldagi har bir qatorning takrorlanmas "ID"si. U doimo `UNIQUE` va `NOT NULL` bo'ladi.

### FOREIGN KEY (Tashqi Kalit)

Boshqa jadvalning asosiy kalitiga bog'langan ustun. U ma'lumotlar yaxlitligini (**Referential Integrity**) ta'minlaydi.

---

## 3. O'chirish va Yangilash Qoidalari (ON DELETE / UPDATE)

Tashqi kalitlar bilan ishlaganda, asosiy ma'lumot o'chirilganda bog'liq ma'lumotlar nima bo'lishini belgilashimiz shart:

* **CASCADE:** Asosiy yozuv o'chsa, unga bog'liq barcha yozuvlar ham o'chib ketadi.
* **SET NULL:** Asosiy yozuv o'chsa, bog'liq ustun qiymati bo'sh (`NULL`) bo'lib qoladi.
* **RESTRICT / NO ACTION:** Bog'liq ma'lumot bor ekan, asosiy yozuvni o'chirishga ruxsat bermaydi.

```sql
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    post_id INT REFERENCES posts(id) ON DELETE CASCADE -- Post o'chsa, kommentlar ham o'chadi
);

```

---

## Professional Maslahatlar

1. **Har doim Primary Key ishlating:** Identifikatorsiz jadval — boshqarib bo'lmaydigan ma'lumotlar to'plamidir.
2. **Foreign Key — bu himoya:** Ba'zida tezlik uchun FK ishlatmaslikni maslahat berishadi, lekin bu ma'lumotlar bazasida "yetim" (orphan) yozuvlar paydo bo'lishiga olib keladi.
3. **Indekslash:** Tashqi kalit (Foreign Key) ustunlariga indeks qo'yishni unutmang. Bu jadvallarni birlashtirib o'qishda (`JOIN`) tezlikni bir necha barobar oshiradi.

```sql
-- Tashqi kalit uchun indeks yaratish
CREATE INDEX idx_posts_author_id ON posts(author_id);

```

---

## Xulosa

Bog'liqliklar bazani tartibli va ishonchli qiladi. To'g'ri tanlangan o'chirish qoidalari (`CASCADE` yoki `SET NULL`) esa dastur mantiqini soddalashtiradi.

---

## Keyingi mavzu: [SQL Amaliyot Mashqlari](10-sql-practice-tasks.md)

**O'rganishda davom etamiz**
