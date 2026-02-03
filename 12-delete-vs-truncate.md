# Ma'lumotlarni O'chirish: DELETE va TRUNCATE Farqi

Ba'zan bazadagi barcha ma'lumotlarni tozalash kerak bo'lib qoladi. Bunda ko'pchilik `DELETE` buyrug'idan foydalanadi, lekin katta hajmdagi ma'lumotlar bilan ishlaganda bu juda sekin jarayon ekanini ko'rishimiz mumkin. Keling, buni amalda sinab ko'ramiz.

## 1. Tajriba uchun "Mock Data" tayyorlash

Avval 10 millionta qatorga ega bo'lgan ulkan jadval yaratamiz. Havotirlanmang, noutbugingiz hali ham ishlamoqda, shunchaki bazaga ma'lumot yozish biroz vaqt oladi.

```sql
-- Jadval yaratish
CREATE TABLE users (
    id BIGSERIAL PRIMARY KEY,
    first_name VARCHAR(50),
    age SMALLINT
);

-- 10 millionta qator qo'shish
INSERT INTO users (first_name, age)
SELECT 'User_' || gn AS first_name,
       (random() * 80 + 10)::SMALLINT
FROM generate_series(1, 10000000) AS gn;
```

`INSERT` yakunlangach, ma'lumotlar borligini tekshiramiz:

```sql
SELECT COUNT(*) FROM users; -- 10,000,000 chiqishi kerak
```

---

## 2. DELETE — Sekin, lekin ehtiyotkor

Endi barcha ma'lumotlarni `DELETE` yordamida o'chirishga harakat qilamiz:

```sql
DELETE FROM users;
```

**Nega bu sekin?**
`DELETE` har bir qatorni bitta-bitta o'qiydi, uni o'chiradi va bu amalni tranzaksiyalar logiga (hisobotiga) yozadi. Agar 10 millionta qator bo'lsa, u 10 million marta "o'chirdim" deb hisobot yozib chiqadi. Bu esa vaqt va resurs talab qiladi.

---

## 3. TRUNCATE — "Raketa" tezligida tozalash

Yana yuqoridagi kod orqali 10 millionta qatorni bazaga qaytaramiz va endi `TRUNCATE` buyrug'ini sinab ko'ramiz:

```sql
TRUNCATE TABLE users;
```

**BOOM!** Bir soniyadan kamroq vaqt ichida barcha ma'lumotlar g'oyib bo'ldi.

**Nega bu tez?**
`TRUNCATE` qatorlarni bitta-bitta o'qib o'tirmaydi. U jadvalning ichini butunlay bo'shatadi (bloklarni deallokatsiya qiladi). U hisobot yozib o'tirmaydi, shunchaki jadvalni yangidek bo'sh holatga keltiradi.

---

## Farqlar jadvali

| Xususiyat | DELETE | TRUNCATE |
|-----------|--------|----------|
| **Buyruq turi** | **DML** (Data Manipulation Language) | **DDL** (Data Definition Language) |
| **Tezlik** | Sekin (qatorlar bo'ylab yuradi) | Juda tez (jadvalni bo'shatadi) |
| **WHERE sharti** | Ishlatish mumkin (tanlab o'chirish) | Ishlatib bo'lmaydi (hammasini o'chiradi) |
| **Log (Hisobot)** | Har bir qator uchun log yozadi | Faqat jadval bo'shatilgani haqida yozadi |
| **ID (Identity)** | ID sanashni davom ettiradi | ID sanashni boshidan boshlaydi (Restart) |

---

* **DELETE:** Faqat ma'lum bir shart asosida (masalan, `WHERE id = 5`) qatorlarni o'chirish uchun ishlating.
* **TRUNCATE:** Agar butun jadvalni tozalab, uni yangidek qilib qo'ymoqchi bo'lsangiz ishlating.
* **DROP:** Agar jadvalning o'zi (ustunlari va strukturasi bilan birga) umuman kerak bo'lmasa ishlating.

> `DELETE` buyrug'i jadvalni o'chirmaydi, u faqat ichidagi **qatorlarni** (yozuvlarni) o'chiradi. `TRUNCATE` ham jadval strukturasini (ustunlarini) saqlab qoladi. Faqat `DROP` jadvalni butunlay yo'q qiladi.

O'rganishda davom etamiz!
