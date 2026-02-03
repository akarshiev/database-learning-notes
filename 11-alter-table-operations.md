# Jadvallar Boshqaruvi: ALTER TABLE

SQL Basics darslaridagi 6-topshiriqni eslaysizmi? Unda `books` jadvaliga `author_id` ustunini qo'shib, uni `authors` jadvali bilan bog'lash so'ralgan edi. Agar o'shanda biroz ikkilangan bo'lsangiz, demak hozir aynan **ALTER TABLE** mavzusini o'rganish vaqti keldi.

Tasavvur qiling, siz jadval yaratib bo'ldingiz, ichida ma'lumotlar bor. Lekin to'satdan yangi ustun qo'shish, ma'lumot turini o'zgartirish yoki biror cheklovni (constraint) olib tashlash kerak bo'lib qoldi. Jadvalni o'chirib qaytadan yaratish - eng yomon yo'l, chunki hamma ma'lumot yo'qoladi. Bizga esa **ALTER TABLE** yordam beradi.

> **ALTER TABLE** - mavjud jadvalning tuzilmasini (skiletini) ma'lumotlarga zarar yetkazmagan holda o'zgartirish uchun ishlatiladigan buyruqdir.

---

## 1. Ustunlar bilan ishlash

### Ustun qo'shish (ADD COLUMN)

Jadvalga yangi ma'lumot maydoni qo'shish uchun:

```sql
ALTER TABLE students
ADD COLUMN age SMALLINT;
```

> **Pro Tip:** Inson yoshi odatda 100 dan oshmagani uchun `INT` emas, `SMALLINT` ishlatish xotira resurslarini tejaydi.

### Ustunni o'chirish (DROP COLUMN)

Keraksiz ustundan qutulish:

```sql
ALTER TABLE students
DROP COLUMN age;
```

**Ogohlantirish:** Ustun o'chirilishi bilan uning ichidagi barcha ma'lumotlar ham birga yo'qoladi!

### Ustun nomini o'zgartirish (RENAME COLUMN)

```sql
ALTER TABLE students
RENAME COLUMN name TO full_name;
```

---

## 2. Ma'lumot turlari va shartlarni o'zgartirish

### Ustun turini o'zgartirish (TYPE)

Mavjud ustun turini boshqasiga almashtirish:

```sql
ALTER TABLE students
ALTER COLUMN age TYPE SMALLINT;
```
**Eslatma:** Ma'lumot turlari bir-biriga mos bo'lishi kerak (masalan, `TEXT`ni `INT`ga shunchaki aylantirib bo'lmaydi).

### NOT NULL va DEFAULT qiymatlar

Ustunni majburiy qilish yoki standart qiymat biriktirish:

```sql
-- Majburiy qilish
ALTER TABLE students
ALTER COLUMN age SET NOT NULL;

-- Standart qiymat (masalan, 18 yosh)
ALTER TABLE students
ALTER COLUMN age SET DEFAULT 18;
```

---

## 3. Cheklovlar (Constraints) boshqaruvi

### Constraint qo'shish

Masalan, biror ustunni asosiy kalit (Primary Key) yoki tashqi kalit (Foreign Key) qilmoqchi bo'lsangiz:

```sql
-- Primary Key qo'shish
ALTER TABLE students
ADD CONSTRAINT pk_student PRIMARY KEY (id);

-- Foreign Key qo'shish (Dars boshidagi vazifa yechimi)
ALTER TABLE books
ADD CONSTRAINT fk_book_author 
FOREIGN KEY (author_id) REFERENCES authors(id);
```

### Cheklovni o'chirish

```sql
ALTER TABLE students
DROP CONSTRAINT pk_student;
```

---

## 4. Jadval nomini o'zgartirish

Jadvalning o'zini nomini o'zgartirish:

```sql
ALTER TABLE old_table_name
RENAME TO new_table_name;
```

---

## Murakkab (Kombinatsiyalangan) o'zgarishlar

Bir vaqtning o'zida bir nechta amalni bajarish vaqtni va tizim resurslarini tejaydi:

```sql
ALTER TABLE students
ADD COLUMN kurs INT,
ADD COLUMN fakultet VARCHAR(100),
ALTER COLUMN full_name SET NOT NULL;
```

---
`ALTER TABLE` - bu ma'lumotlar bazasi ustidan to'liq nazorat o'rnatish vositasidir. U orqali siz loyihangiz o'sishi bilan jadvalingizni ham kengaytirib borishingiz mumkin.
