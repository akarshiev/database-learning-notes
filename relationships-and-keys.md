# Bog'liqliklar va Kalitlar

## Bog'liqlik Turlari

### 1. Bir-birga (One-to-One)
Ikkita jadval orasidagi bog'liqlik bo'lib, birinchi jadvaldagi har bir yozuv ikkinchi jadvaldagi faqat bitta yozuv bilan bog'lanadi va aksincha.

**Misol:** 
- Har bir fuqaroning bitta pasporti, har bir pasport faqat bitta fuqaroga tegishli.
- Har bir foydalanuvchining bitta profil ma'lumoti.

```sql
-- Users jadvali (asosiy)
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

-- User_profiles jadvali (bir-birga bog'langan)
CREATE TABLE user_profiles (
    profile_id SERIAL PRIMARY KEY,
    user_id INT UNIQUE NOT NULL,
    full_name VARCHAR(100),
    birth_date DATE,
    phone VARCHAR(20),
    
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
```

### 2. Bir-ko'pga (One-to-Many)
Birinchi jadvaldagi bitta yozuv ikkinchi jadvaldagi bir nechta yozuvlar bilan bog'langan, lekin ikkinchi jadvaldagi har bir yozuv faqat birinchi jadvaldagi bitta yozuvga bog'langan holat.

**Misol:**
- Bir bo'limda ko'p xodimlar ishlashi mumkin, lekin har bir xodim faqat bitta bo'limda ishlaydi.
- Bir muallifning ko'p kitoblari bo'lishi mumkin, lekin har bir kitob faqat bitta muallifga tegishli.

```sql
-- Departments jadvali (bir tomon)
CREATE TABLE departments (
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL,
    manager_id INT
);

-- Employees jadvali (ko'p tomon)
CREATE TABLE employees (
    emp_id SERIAL PRIMARY KEY,
    emp_name VARCHAR(100) NOT NULL,
    department_id INT NOT NULL,
    position VARCHAR(50),
    
    FOREIGN KEY (department_id) REFERENCES departments(dept_id)
);
```

### 3. Ko'p-ko'pga (Many-to-Many)
Birinchi jadvaldagi har bir yozuv ikkinchi jadvaldagi bir nechta yozuvlar bilan bog'langan va ikkinchi jadvaldagi har bir yozuv ham birinchi jadvaldagi bir nechta yozuvlar bilan bog'langan.

**Misol:**
- Talaba bir nechta fanlarni o'qiydi, har bir fan bir nechta talabalar tomonidan o'qiladi.
- Kitob bir nechta kategoriyalarga tegishli bo'lishi mumkin, har bir kategoriyada ko'plab kitoblar bo'lishi mumkin.

```sql
-- Students jadvali
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    enrollment_year INT
);

-- Courses jadvali
CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    credits INT
);

-- Bog'lovchi jadval (Many-to-Many)
CREATE TABLE student_courses (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE DEFAULT CURRENT_DATE,
    grade DECIMAL(3,2),
    
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE,
    UNIQUE(student_id, course_id) -- Bir talaba bir kursni bir marta o'qishi
);
```

## Kalitlar (Keys)

### PRIMARY KEY (Asosiy Kalit)
Bu ustunning qiymati har bir qator uchun unikal va NULL bo'lmasligi shart. U jadvaldagi har bir yozuvni aniq identifikatsiya qiluvchi "pasport seriyasi"ga o'xshaydi.

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY, -- id endi birlamchi kalit
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE
);

-- Murakkab asosiy kalit (Composite Primary Key)
CREATE TABLE order_items (
    order_id INT,
    product_id INT,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2),
    
    PRIMARY KEY (order_id, product_id)
);
```

### FOREIGN KEY (Tashqi Kalit)
Bu bir jadvaldagi ustunni boshqa jadvalning PRIMARY KEY'iga bog'laydigan "havola"dir. Bu ma'lumotlar yaxlitligini ta'minlaydi.

```sql
CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    content TEXT,
    author_id INT NOT NULL,

    FOREIGN KEY (author_id) REFERENCES users(id)
);
```

## Amaliy Misollar

### 1. Ma'lumot kiritish va tekshirish

```sql
-- Users jadvaliga ma'lumot kiritamiz
INSERT INTO users (username, email) 
VALUES ('ali', 'ali@example.com'), 
       ('vali', 'vali@example.com');

-- Kiritilgan ma'lumotlarni ko'rish
SELECT * FROM users;

-- Posts jadvaliga ma'lumot kiritamiz
-- To'g'ri ma'lumot kiritish (mavjud user_id bilan)
INSERT INTO posts (title, author_id) 
VALUES ('Birinchi post', 1), 
       ('Ikkinchi post', 2);

-- Xato ma'lumot kiritish (mavjud bo'lmagan author_id bilan)
INSERT INTO posts (title, author_id) 
VALUES ('Xato post', 5); -- Bu xato beradi! "Foreign key violation"
```

### 2. ON DELETE va ON UPDATE qoidalari

```sql
-- Null qiymatlar bilan ishlash
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    post_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE SET NULL
);

-- Kaskad o'chirish (post o'chirilganda, unga tegishli izohlar ham o'chiriladi)
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    post_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE
);

-- Kaskad yangilash
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    post_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (post_id) REFERENCES posts(id) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
);
```

### 3. Amaliy loyiha - Blog tizimi

```sql
-- To'liq blog tizimi
CREATE TABLE authors (
    author_id SERIAL PRIMARY KEY,
    author_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    bio TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    category_name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT
);

CREATE TABLE blog_posts (
    post_id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    author_id INT NOT NULL,
    category_id INT,
    is_published BOOLEAN DEFAULT FALSE,
    published_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (author_id) REFERENCES authors(author_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(category_id) ON DELETE SET NULL
);

CREATE TABLE tags (
    tag_id SERIAL PRIMARY KEY,
    tag_name VARCHAR(50) UNIQUE NOT NULL
);

-- Many-to-Many: Posts va Tags o'rtasida
CREATE TABLE post_tags (
    post_id INT NOT NULL,
    tag_id INT NOT NULL,
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    PRIMARY KEY (post_id, tag_id),
    FOREIGN KEY (post_id) REFERENCES blog_posts(post_id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tags(tag_id) ON DELETE CASCADE
);
```

## Kalitlardan foydalanishning afzalliklari va kamchiliklari

### Afzalliklar:
1. **Ma'lumotlar butunligini saqlaydi** - noto'g'ri ma'lumot kiritishning oldini oladi
2. **Bog'liq ma'lumotlar o'rtasida aniq munosabatlarni o'rnatadi** - jadvallar orasidagi bog'liqlik aniq belgilanadi
3. **"Yetim" yozuvlarni oldini oladi** (orphaned records) - asosiy jadvalda mavjud bo'lmagan yozuvlarni kiritish imkoniyati yo'q
4. **Optimallashtirilgan so'rovlar** - bog'langan jadvallardan tez ma'lumot olish
5. **Ma'lumotlar takrorlanishini kamaytiradi** - normalizatsiyani ta'minlaydi

### Kamchiliklari:
1. **Cheklovlar** - ma'lumot kiritish va o'chirish jarayonlarida qo'shimcha tekshiruvlar
2. **Ishlash tezligi** - katta hajmdagi ma'lumotlar bilan ishlashda ba'zan ishlashni sekinlashtirishi mumkin
3. **Murakkablik** - jadvallar o'rtasidagi bog'liqliklar murakkablashib ketishi mumkin
4. **Microservice arxitekturasida qiyinchilik** - har xil servicelar o'rtasida bog'liqlik o'rnatish qiyin

## Amaliy Maslahatlar

1. **Har doim PRIMARY KEY ishlating** - har bir jadvalning identifikatori bo'lishi kerak
2. **FOREIGN KEY ishlating** - bog'liq ma'lumotlar o'rtasida yaxlitlikni ta'minlash uchun
3. **ON DELETE/UPDATE qoidalarini tanlang**:
   - `CASCADE` - bog'liq yozuvlarni ham o'chirish/yangilash
   - `SET NULL` - bog'liq yozuvlarni NULL qilish
   - `RESTRICT` - cheklash (standart)
4. **Ko'p-ko'pga bog'liqliklarda bog'lovchi jadval ishlating**
5. **Indekslardan foydalaning** - FOREIGN KEY ustunlarini indekslash tezlikni oshiradi

```sql
-- Indeks qo'shish
CREATE INDEX idx_posts_author_id ON posts(author_id);
CREATE INDEX idx_comments_post_id ON comments(post_id);
```

## Xulosa

Kalitlar va bog'liqliklar - relatsion ma'lumotlar bazalarining asosi. Ularni to'g'ri ishlatish:
- Ma'lumotlar yaxlitligini ta'minlaydi
- Tizimning ishonchliligini oshiradi
- So'rovlarning tezligini yaxshilaydi
- Loyihani bo'lajakda kengaytirishni osonlashtiradi
