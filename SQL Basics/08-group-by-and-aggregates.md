# GROUP BY va Ilg'or Tahliliy So'rovlar

Ma'lumotlar bazasidan shunchaki qatorlarni olish emas, balki ularni guruhlash va tahlil qilish (hisobotlar tayyorlash) real loyihalarda eng ko'p bajariladigan vazifadir.

## 1. GROUP BY va Agregat Funksiyalar

`GROUP BY` operatori bir xil qiymatga ega qatorlarni guruhlarga jamlaydi. Bu guruhlar ustida tahlil o'tkazish uchun agregat funksiyalaridan foydalanamiz.

### Agregat Funksiyalar Jadvali

| Funksiya | Vazifasi | Misol |
| --- | --- | --- |
| **COUNT()** | Qatorlar sonini sanaydi | `COUNT(*) AS jami` |
| **SUM()** | Qiymatlar yig'indisini hisoblaydi | `SUM(price)` |
| **AVG()** | O'rtacha qiymatni topadi | `AVG(grade)` |
| **MAX() / MIN()** | Eng katta va eng kichik qiymat | `MAX(salary)` |

**Amaliy misol:**

```sql
-- Har bir shahardagi talabalar sonini aniqlash
SELECT city, COUNT(*) AS student_count
FROM students 
GROUP BY city;

```

---

## 2. HAVING — Guruhlarni Filtrlash

Ko'pchilik `WHERE` va `HAVING`ni adashtiradi. Ularning farqi juda oddiy:

* **WHERE:** Guruhlashdan **oldin** ishlaydi (qatorlarni filtrlaydi).
* **HAVING:** Guruhlashdan **keyin** ishlaydi (guruh natijalarini filtrlaydi).

```sql
-- Kamida 5 ta post yozgan mualliflarni topish
SELECT author_id, COUNT(*) AS post_count
FROM posts
GROUP BY author_id
HAVING COUNT(*) > 5;

```

---

## 3. To'plamlar bilan ishlash (UNION, INTERSECT, EXCEPT)

Ba'zida ikki xil so'rov natijalarini solishtirish yoki birlashtirish kerak bo'ladi.

* **UNION:** Ikkita so'rov natijasini birlashtiradi (dublikatlarni olib tashlaydi).
* **INTERSECT:** Ikkala so'rovda ham mavjud bo'lgan umumiy qatorlarni topadi.
* **EXCEPT:** Birinchi so'rovda bor, lekin ikkinchisida yo'q ma'lumotlarni topadi.

```sql
-- Ham mijoz, ham yetkazib beruvchi bo'lgan shaharlar
SELECT city FROM customers
INTERSECT
SELECT city FROM suppliers;

```

---

## 4. Murakkab Guruhlash (CUBE, ROLLUP, GROUPING SETS)

Katta hajmdagi ma'lumotlardan ko'p o'lchovli hisobotlar (OLAP) tayyorlashda ushbu operatorlar qo'l keladi.

### ROLLUP (Ierarxik yig'indi)

Zanjir bo'yicha yig'indilarni hisoblaydi: Masalan, Shahar -> Viloyat -> Mamlakat -> Jami.

```sql
SELECT country, region, city, SUM(sales)
FROM sales
GROUP BY ROLLUP(country, region, city);

```

### CUBE (Barcha kombinatsiyalar)

Berilgan ustunlarning barcha mumkin bo'lgan kombinatsiyalari bo'yicha jami hisob-kitoblarni chiqaradi.

### GROUPING SETS (Tanlangan guruhlar)

Faqat sizga kerakli bo'lgan o'lchovlar bo'yicha guruhlaydi. Bu bir nechta `GROUP BY` so'rovlarini `UNION` bilan ulab chiqqandan ko'ra ancha tezroq ishlaydi.

---

## Real Loyiha Misoli: Savdo Hisoboti

Veb-saytingiz uchun oylik va kategoriyalar bo'yicha umumiy daromad hisobotini quyidagicha olishingiz mumkin:

```sql
SELECT 
    category,
    EXTRACT(MONTH FROM order_date) AS oy,
    SUM(amount) AS daromad,
    COUNT(id) AS buyurtmalar_soni
FROM orders
WHERE status = 'completed'
GROUP BY ROLLUP(category, oy)
ORDER BY category, oy;

```

## Oltin Qoidalar

1. **SELECT qoidasi:** `GROUP BY` ishlatilganda, `SELECT` qismida faqat guruhlanayotgan ustun yoki agregat funksiya qatnashishi mumkin.
2. **Ishlash tartibi:** 1. FROM
2. WHERE
3. GROUP BY
4. HAVING
5. SELECT
6. ORDER BY
7. LIMIT
3. **NULL qiymatlar:** `GROUP BY` NULL qiymatlarni bitta alohida guruh sifatida qabul qiladi.

---

## Keyingi mavzu: [Bog'liqliklar va Kalitlar](09-relationships-and-keys.md)

**O'rganishda davom etamiz**
