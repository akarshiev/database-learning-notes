# Ma'lumotlarni Boshqarish: DML va Asosiy Buyruqlar

Ma'lumotlar bazasi bilan ishlashda biz SQL buyruqlarini bir nechta guruhlarga bo'lamiz. Ulardan eng ko'p ishlatiladigan guruhi — **DML** hisoblanadi.

### DML o'zi nima?

**DML (Data Manipulation Language)** — bu ma'lumotlarni manipulyatsiya qilish (boshqarish) tili. Agar biz jadvalning o'zini emas (ustunlarini emas), balki uning ichidagi ma'lumotlarni (satrlarni) o'zgartirmoqchi bo'lsak, DML buyruqlaridan foydalanamiz.

DML tarkibiga quyidagi asosiy amallar kiradi:

1. **INSERT** (Ma'lumot qo'shish)
2. **UPDATE** (Ma'lumotni tahrirlash)
3. **DELETE** (Ma'lumotni o'chirish)
4. **SELECT** (Ma'lumotni o'qish/tanlash — ba'zan bu DQL deb ham ataladi)

---

## 1. INSERT — Yangi yozuv qo'shish

Bazaga yangi satr kiritish uchun ishlatiladi. Bunda jadvaldagi qaysi ustunlarga ma'lumot berayotganimizni aniq ko'rsatishimiz kerak.

```sql
INSERT INTO customers (name, phone, birth_date)
VALUES ('Akbar', '+998909876543', '1990-12-15');

```

**Eslatmalar:**

* **DEFAULT qiymatlar:** Agar `city` yoki `status` ustunlarini yozmasak, baza ularni avtomatik belgilangan standart qiymatlar bilan to'ldiradi.
* **NOT NULL xatosi:** Agar majburiy ustunni tashlab ketsangiz, PostgreSQL ma'lumotni qabul qilmaydi va xato qaytaradi.

---

## 2. UPDATE — Ma'lumotni tahrirlash

Mavjud ma'lumot o'zgarganda (masalan, mijoz telefon raqami o'zgarsa) ishlatiladi.

```sql
UPDATE customers
SET city = 'Samarqand'
WHERE id = 1;

```

**MUHIM OGOHLANTIRISH:** `UPDATE` buyrug'ini hech qachon `WHERE` shartisiz ishlatmang. Agar `WHERE` qismini yozmasangiz, jadvaldagi barcha satrlar yangilanib ketadi.

---

## 3. DELETE — Yozuvni o'chirish

Keraksiz satrlarni bazadan olib tashlash uchun ishlatiladi.

```sql
DELETE FROM customers
WHERE id = 1;

```

**DIQQAT:** `DELETE` buyrug'ida ham `WHERE` sharti juda muhim. Shartsiz yozilgan buyruq jadvalni butunlay bo'shatib qo'yadi.

---

## 4. DROP TABLE — Jadvalni yo'q qilish

Bu buyruq DML emas, balki **DDL (Data Definition Language)** guruhiga kiradi, chunki u jadvalning o'zini (strukturasini) o'chirib tashlaydi.

```sql
DROP TABLE customers;

```

**Farqi:**

* `DELETE` — Jadval ichidagi ma'lumotlarni tozalaydi, jadvalning o'zi (ustunlari) qoladi.
* `DROP` — Jadvalni hamma narsasi bilan bazadan yo'q qiladi.

---

## Xavfsizlik bo'yicha tavsiyalar

1. **WHERE shartini tekshiring:** Har doim `UPDATE` yoki `DELETE` bajarishdan oldin, xuddi shu shart bilan `SELECT` qilib ko'ring. Agar `SELECT` siz o'chirmoqchi bo'lgan ma'lumotni chiqarsa, keyin amalni bajaring.
2. **Tranzaksiyalar:** Agar katta o'zgarishlar qilayotgan bo'lsangiz, `BEGIN;` va `COMMIT;` amallaridan foydalaning. Bu xato qilib qo'ysangiz, o'zgarishni ortga qaytarish imkonini beradi.
3. **Zaxira (Backup):** Muhim amallardan oldin ma'lumotlar bazasining nusxasini saqlab qo'yish professional yondashuvdir.

---

## Keyingi mavzu: [So'rovlar Ustida Amallar: SELECT va Ma'lumotlarni Filtrlash](07-select-and-filtering.md)

**O'rganishda davom etamiz**
