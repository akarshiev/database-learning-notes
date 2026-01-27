# GROUP BY va Ilg'or So'rovlar

## GROUP BY - Guruhlash

Ba'zida bizga alohida qatorlar emas, balki ularning guruhlari haqida umumiy ma'lumot kerak bo'ladi. GROUP BY qatorlarni bir xil qiymatga ega ustunlar bo'yicha guruhlaydi.

### Asosiy Misol

```sql
SELECT is_active, COUNT(*) AS soni
FROM student 
GROUP BY is_active;
```

**Natija:**
```
is_active | soni
----------|-----
true      | 25
false     | 10
```

### GROUP BY qoidalari:
1. SELECT qismida faqat guruhlangan ustun yoki agregat funksiyalar bo'lishi mumkin
2. Har bir guruh uchun bitta natija qaytariladi

```sql
-- Har bir shahardagi talabalar soni
SELECT city, COUNT(*) 
FROM students 
GROUP BY city;

-- Har bir kursdagi o'rtacha baho
SELECT course_id, AVG(grade) AS average_grade
FROM grades
GROUP BY course_id;
```

## Agregat Funksiyalar

| Funksiya | Tavsif | Misol |
|----------|---------|--------|
| `COUNT()` | Guruhdagi qatorlar soni | `COUNT(*) AS total` |
| `SUM()` | Guruhdagi qiymatlar yig'indisi | `SUM(price) AS total_price` |
| `AVG()` | O'rtacha qiymat | `AVG(age) AS average_age` |
| `MAX()` | Eng katta qiymat | `MAX(salary) AS max_salary` |
| `MIN()` | Eng kichik qiymat | `MIN(price) AS min_price` |

### Amaliy Misollar

```sql
-- Har bir avtorning postlari soni
SELECT
    author_id,
    COUNT(*) AS post_count
FROM posts
GROUP BY author_id;

-- Natija:
-- author_id | post_count
-- ----------|-----------
-- 5         | 2
-- 12        | 1

-- Har bir mahsulot kategoriyasidagi o'rtacha narx
SELECT
    category,
    AVG(price) AS average_price,
    MIN(price) AS cheapest,
    MAX(price) AS most_expensive,
    COUNT(*) AS product_count
FROM products
GROUP BY category;

-- Har bir oydagi jami savdo
SELECT
    EXTRACT(MONTH FROM sale_date) AS month,
    SUM(amount) AS total_sales
FROM sales
GROUP BY EXTRACT(MONTH FROM sale_date)
ORDER BY month;
```

## HAVING - Guruhlarni Filtrlash

WHERE alohida qatorlarni filtrlasa, HAVING butun guruhlarni agregat funksiya natijasi bo'yicha filtrlaydi. U har doim GROUP BYdan keyin yoziladi.

```sql
-- Faqat 5 tadan ko'p post yozgan avtorlarni topish
SELECT
    author_id,
    COUNT(*) AS post_count
FROM posts
GROUP BY author_id
HAVING COUNT(*) > 5;

-- O'rtacha bahosi 80 dan yuqori bo'lgan kurslar
SELECT
    course_id,
    AVG(grade) AS average_grade
FROM grades
GROUP BY course_id
HAVING AVG(grade) > 80;

-- Jami savdosi 10000 dan oshgan xodimlar
SELECT
    employee_id,
    SUM(sale_amount) AS total_sales
FROM sales
GROUP BY employee_id
HAVING SUM(sale_amount) > 10000;
```

### WHERE vs HAVING farqi:
- **WHERE** → guruhlashdan oldin ishlaydi, individual qatorlarni filtrlaydi
- **HAVING** → guruhlashdan keyin ishlaydi, butun guruhlarni filtrlaydi

```sql
-- WHERE va HAVING birgalikda
SELECT
    department_id,
    AVG(salary) AS avg_salary
FROM employees
WHERE hire_date > '2020-01-01'  -- 2020 yildan keyin ishga olinganlar
GROUP BY department_id
HAVING AVG(salary) > 50000;     -- O'rtacha maoshi 50000 dan yuqori bo'lgan bo'limlar
```

---

## Ilg'or SQL Operatorlari

### 1. UNION - Birlashtirish
UNION ikkita yoki undan ortiq so'rov natijalarini birlashtirish vositasi.

```sql
-- Ikkita jadvaldan shaharlar ro'yxatini birlashtirish
SELECT city FROM customers
UNION
SELECT city FROM suppliers
ORDER BY city;

-- Dublikatlar bilan birlashtirish
SELECT product_name FROM food_products
UNION ALL
SELECT product_name FROM beverage_products;
```

**Qo'llanilishi**: Bir xil formatdagi, lekin turli manbalardagi ma'lumotlarni jamlash kerak bo'lganda.

### 2. INTERSECT - Kesishma
INTERSECT ikki so'rov orasidagi kesishmani topadi.

```sql
-- Mijozlar ham, yetkazib beruvchilar ham joylashgan shaharlar
SELECT city FROM customers
INTERSECT
SELECT city FROM suppliers;

-- Ikkala toifadagi mahsulotlar
SELECT product_id FROM electronics
INTERSECT
SELECT product_id FROM clearance_items;
```

**Qo'llanilishi**: "Kimlar ikkala guruhda ham bor?" savoliga javob topishda.

### 3. EXCEPT - Farq
EXCEPT operatori teskari ishlaydi: birinchi so'rovda bor, lekin ikkinchisida yo'q bo'lgan qatorlarni qaytaradi.

```sql
-- Faqat mijozlar bor, lekin yetkazib beruvchilar yo'q bo'lgan shaharlar
SELECT city FROM customers
EXCEPT
SELECT city FROM suppliers;

-- Sotuvda bor, lekin hali buyurtma qilinmagan mahsulotlar
SELECT product_id FROM products
EXCEPT
SELECT product_id FROM order_details;
```

**Qo'llanilishi**: "Bir joyda bor, ikkinchisida yo'q" vaziyatlarda.

## Guruhlashning Ilg'or Usullari

### 4. GROUPING SETS
GROUPING SETS bir so'rovda bir nechta turli GROUP BY natijalarini olish imkonini beradi.

```sql
SELECT 
    region, 
    product_category, 
    SUM(sales) AS total_sales
FROM sales
GROUP BY GROUPING SETS (
    (region, product_category),  -- hudud va mahsulot turi bo'yicha
    (region),                    -- faqat hudud bo'yicha
    (product_category),          -- faqat mahsulot turi bo'yicha
    ()                           -- jami umumiy yig'indi
);
```

### 5. CUBE Operatori
CUBE barcha mumkin bo'lgan kombinatsiyalarni guruhlaydi.

```sql
SELECT 
    region, 
    product, 
    year, 
    SUM(sales) AS total_sales
FROM sales
GROUP BY CUBE(region, product, year);
```

Bu natijada quyidagilarni beradi:
- Har bir (region, product, year) kombinatsiyasi
- Har bir (region, product)
- Har bir (product, year)
- Har bir (region, year)
- Va umumiy yig'indi

### 6. ROLLUP Operatori
ROLLUP ierarxik tartibda jamlaydi ("pastdan yuqoriga" yig'indi).

```sql
-- Mamlakat → Viloyat → Shahar bo'yicha sotuvlar
SELECT 
    country, 
    region, 
    city, 
    SUM(sales) AS total_sales
FROM sales
GROUP BY ROLLUP(country, region, city);

-- Vaqt bo'yicha
SELECT 
    year, 
    quarter, 
    month, 
    SUM(revenue) AS total_revenue
FROM financial_data
GROUP BY ROLLUP(year, quarter, month);
```

**Natijada siz:**
1. Har bir shahar bo'yicha yig'indi
2. Har bir region bo'yicha jami
3. Har bir country bo'yicha jami
4. Va umumiy jami ko'rasiz

## Amaliy Loyiha Misoli

```sql
-- Onlayn do'kon uchun hisobot tizimi
SELECT 
    -- Guruhlash
    category,
    EXTRACT(YEAR FROM order_date) AS year,
    EXTRACT(MONTH FROM order_date) AS month,
    
    -- Statistika
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_items_sold,
    SUM(price * quantity) AS total_revenue,
    AVG(price) AS average_item_price
    
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id

-- Filtrlash
WHERE o.status = 'completed'
    AND o.order_date >= '2024-01-01'
    
-- Guruhlash
GROUP BY GROUPING SETS (
    (category, year, month),  -- Detal hisobot
    (category, year),         -- Kategoriya va yil bo'yicha
    (category),               -- Faqat kategoriya bo'yicha
    ()                        -- Umumiy statistika
)

-- Saralash
ORDER BY 
    GROUPING(category), 
    GROUPING(year), 
    category, 
    year DESC, 
    month DESC
    
-- Sahifalash
LIMIT 100;
```

## Xulosa

1. **GROUP BY** - ma'lumotlarni guruhlash uchun
2. **HAVING** - guruhlarni filtrlash uchun
3. **UNION/INTERSECT/EXCEPT** - so'rov natijalarini birlashtirish va taqqoslash
4. **GROUPING SETS/CUBE/ROLLUP** - ko'p o'lchovli tahlillar uchun

Bu operatorlar katta hajmdagi ma'lumotlarni tahlil qilish, hisobotlar tayyorlash va qaror qabul qilishda yordam beradi.
