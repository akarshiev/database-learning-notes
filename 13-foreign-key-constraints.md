# Foreign Key va Ma'lumotlar Yaxlitligi (Referential Integrity)

Ma'lumotlar bazasida jadvallar bir-biri bilan bog'langanda, eng muhim masala - bu ma'lumotlarning bir-biriga mos kelishidir. Keling, bir misol ko'ramiz.

## 1. Jadvallarni yaratish va bog'lash

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE posts (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    user_id INT REFERENCES users(id) -- Foreign Key bog'lanishi
);

-- Ma'lumotlarni kiritamiz
INSERT INTO users(name) VALUES ('Abdukarim'), ('Robin');

INSERT INTO posts(title, user_id) VALUES 
('Keep Learning!', 1), 
('Hello World!', 2), 
('Who will cry when you die?', 2);
```

### Savol: Agar foydalanuvchi o'chib ketsa, unga bog'langan postlar nima bo'ladi?

Agar siz hozir `DELETE FROM users WHERE id = 2;` buyrug'ini bersangiz, SQL xatolik qaytaradi. Chunki `posts` jadvalida ID=2 bo'lgan foydalanuvchiga tegishli qatorlar mavjud. Buni **Referential Integrity** (Ma'lumotlar yaxlitligi) cheklovi deyiladi - Foreign Key ularning asossiz o'chib ketishiga yo'l qo'ymaydi.

---

## 2. Constraint (Cheklov) tahlili va o'zgartirish

Jadvalimizda qanday cheklovlar borligini ko'rish uchun `psql` terminalida quyidagi buyruqni beramiz:
`\d posts` (bu "describe" buyrug'i hisoblanadi).

Natijada `Foreign-key constraints` bo'limida bazamiz avtomatik tarzda yaratgan cheklov nomini (masalan, `posts_user_id_fkey`) ko'ramiz. Ushbu cheklovni o'zgartirish uchun avval uni o'chirib, so'ng yangi qoidalar bilan qayta yaratishimiz kerak.

```sql
-- Eskisini o'chiramiz
ALTER TABLE posts DROP CONSTRAINT posts_user_id_fkey;

-- Yangi qoida (ON DELETE CASCADE) bilan qo'shamiz
ALTER TABLE posts
ADD CONSTRAINT posts_user_id_fkey 
FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE;
```

---

## 3. ON DELETE harakatlari (Actions)

Foydalanuvchi (Parent) o'chirilganda unga bog'langan ma'lumotlar (Child) nima qilishi kerakligini belgilash uchun `ON DELETE <ACTION>` shartidan foydalanamiz.

### Mavjud qoidalar (Actions):

| Action | Tavsif |
|--------|---------|
| **RESTRICT** | Parent element o'chirilishiga yo'l qo'ymaydi, agar kamida bitta Child element mavjud bo'lsa. Xatolik darhol beriladi. |
| **NO ACTION** | Standart (default) qiymat. `RESTRICT`ga o'xshaydi, lekin u tranzaksiya tugashini kutadi (deferrable checks). |
| **CASCADE** | Parent qator o'chirilsa, unga bog'langan barcha Child qatorlar ham avtomatik o'chib ketadi. |
| **SET NULL** | Parent qator o'chirilsa, Child jadvaldagi `user_id` ustuni `NULL` bo'lib qoladi. |
| **SET DEFAULT** | Parent o'chirilsa, Child qiymati siz jadvalda belgilagan `DEFAULT` qiymatga o'zgaradi. |

---

## 4. Qachon qay birini ishlatish kerak?

* **CASCADE:** Agar Child ma'lumotlar (masalan, postga yozilgan izohlar) Parent (post) siz hech qanday ma'noga ega bo'lmasa, ularni o'chirish kerak.
* **SET NULL / SET DEFAULT:** Agar ma'lumotlar o'zi mustaqil ahamiyatga ega bo'lsa va egalik qiluvchi o'chib ketsa ham saqlanib qolishi kerak bo'lsa (masalan, muallif o'chganda maqolalar saqlanib qolishi).
* **RESTRICT:** Agar ma'lumotlarni tasodifiy o'chirib yuborishdan himoyalanish kerak bo'lsa.

Parent-Child munosabatlarida bog'liqlikni to'g'ri boshqarish bazaning "toza" saqlanishini ta'minlaydi. Shuni unutmangki, Foreign Key faqat o'chirishda emas, balki yangilashda ham (`ON UPDATE`) xuddi shu qoidalar asosida ishlashi mumkin.
