# Fayl nomi taklifi: `what-is-database.md`

# Ma'lumotlar Ombori (Database) Nima?

## Tarixi

Avvallari odamlar ma’lumotni yodda saqlashgan. Keyin esa uni yo‘qotmaslik uchun qog‘ozga yozishni o‘ylab topishdi. Savdogarlar ro‘yxatlar tuzdi, soliqchilar yozuvlar yuritdi. Bu biz bilgan ma'lumotlar bazasining ilk ko‘rinishi edi. Faqat barchasi qo‘lda bajarilardi: qidirish qiyin, xatolar ko‘p, yangilash esa juda sekin (chunki qog'ozga yangidan ko'chirish talab qilardi).

1950–60-yillarda kompyuterlar chiqqach, ma’lumotlar qog‘ozdan raqamli fayllarga ko‘chiriladi. Har bir dastur o‘z formatida fayl yaratar va ishlatardi: kimdir `mijozlar.txt`, kimdir `buyurtmalar.csv`. Muammo shundaki, bu fayllar bir-birini "tushunmasdi". Natijada ma'lumot takrorlanib, tartibsiz holga kelardi. Ularni tahlil qilish uchun har biriga alohida logika yozish talab qilardi.

IBM 1960-yillarda IMS nomli tizimni yaratdi. Ma’lumotlar daraxt shaklida (tree) saqlanardi. Keyinchalik tarmoqli model (graph) ham paydo bo‘ldi, lekin ularni boshqarish murakkabroq edi. Dasturchilar har safar kodni o‘zgartirib turishardi. Shu sababli, soddaroq yechim kerak degan xulosaga kelindi.

## Relational Database'ning paydo bo'lishi

1970-yilda Edgar F. Codd ismli olim ma'lumotlarni jadval shaklida saqlashni taklif qildi. Har bir jadvalda ustunlar va satrlar bo‘ladi, ular o‘zaro kalitlar (keys) orqali bog‘lanadi. Bu oddiy g'oya butun sohani o‘zgartirib yubordi.

**Misol:** `students` va `courses` jadvallari o'rtasidagi bog'lanish:

```sql
-- Talabalar jadvali
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);

-- Kurslar jadvali
CREATE TABLE courses (
    id INT PRIMARY KEY,
    course_name VARCHAR(100),
    instructor VARCHAR(100)
);

-- Talaba va kurs o'rtasidagi bog'lanish (yozilish)
CREATE TABLE enrollments (
    student_id INT REFERENCES students(id),
    course_id INT REFERENCES courses(id),
    enrollment_date DATE
);
```

Shu model asosida Oracle, MySQL, PostgreSQL, SQL Server kabi aloqali (relational) tizimlar yaratildi. Relational databaselar ishonchli, ma'lumotlarni aniqlikda saqlaydi, lekin katta hajmli yoki tez o‘zgaradigan ma'lumotlar bilan ishlaganda biroz sustlashardi.

## NoSQL Database'lar

2000-yillar boshida internet portladi, ma'lumotlar hajmi tobora keskin oshib boraverdi. Relational databaselar bunga dosh bera olmay qoladi. Shunda **NoSQL (Not only SQL)** tizimlari paydo bo‘ldi. Ular juda tez, moslashuvchan va turli formatlarni qo'llab-quvvatlay olardi.

### NoSQL turlari va ularning qo'llanilishi:

1. **Redis** – o'ta tezkor, in-memory database. Keshlar uchun ishlatiladi asosan.

```javascript
// Redis misoli: Sessiya ma'lumotlarini saqlash
SET user:1234:session '{"username": "john_doe", "last_login": "2024-01-15"}'
EXPIRE user:1234:session 3600  // 1 soat saqlash
```

2. **MongoDB** – JSON formatida saqlaydi, document database hisoblanadi.

```javascript
// MongoDB misoli: Blog post saqlash
db.posts.insertOne({
    title: "Database nima?",
    author: "Ali Valiyev",
    tags: ["database", "sql", "nosql"],
    content: "Database haqida to'liq ma'lumot...",
    created_at: new Date(),
    comments: [
        {user: "User1", text: "Ajoyib maqola!"},
        {user: "User2", text: "Tushunarli"}
    ]
})
```

3. **Cassandra** – katta loglar va sensor ma'lumotlar uchun juda zo'r tanlov (wide-column db)

```sql
-- Cassandra misoli: Sensor ma'lumotlarini saqlash
CREATE TABLE sensor_data (
    sensor_id uuid,
    timestamp timestamp,
    temperature float,
    humidity float,
    location text,
    PRIMARY KEY (sensor_id, timestamp)
);
```

4. **Neo4j** – tarmoqlar va aloqalarni tahlil qilish uchun ajoyib (graph db)

```cypher
// Neo4j misoli: Ijtimoiy tarmoq aloqalarini saqlash
CREATE (john:Person {name: 'John', age: 30})
CREATE (mary:Person {name: 'Mary', age: 28})
CREATE (john)-[:FRIEND]->(mary)
CREATE (john)-[:WORKS_WITH]->(mary)
```

Bu tizimlar relational database'lardek qat'iy emas, lekin hajm va tezlikda yengilmas.

## Vektor Database'lar

So'nggi yillarda sun'iy intellekt yangi turdagi ma'lumotni talab qila boshladi, ya'ni ma'no asosidagi. Endi so'rovlar "bu so'z aynan shu so'zmi?" emas, balki "mazmun jihatdan o'xshashmi?" shaklida bo'la boshladi.

Vektor bazalar (Pinecone, Milvus, Weaviate va boshqalar) ma'lumotni raqamli fazo nuqtalari (vektorlar) sifatida saqlaydi. Masalan, "it" va "mushuk" bir-biriga yaqin joylashadi, chunki ma'nosi o'xshash.

```python
# Vektor database uchun misol: Mahsulot tavsiyasi
# Har bir mahsulot uchun vektor yaratish
product_vectors = {
    "smartphone": [0.9, 0.1, 0.3, 0.8],
    "laptop": [0.8, 0.2, 0.4, 0.7],
    "headphones": [0.3, 0.9, 0.1, 0.2],
    "watch": [0.2, 0.8, 0.3, 0.1]
}

# Foydalanuvchi qidiruviga o'xshash mahsulotlarni topish
def find_similar(product_name, vectors):
    # Kosinus o'xshashligini hisoblash logikasi
    # ...
    return similar_products
```

## Bugungi kunda database'lar

Hozirgi kunda ko'plab kompaniyalar turli bazalarni birgalikda ishlatishadi:

- **SQL** – qat'iy qoida, bog'liqlik va tranzaksiyalar uchun (banklar, moliya)
- **NoSQL** – tezkor va distributed kengayish uchun (real-time analitika, IoT)
- **Vektor baza** – AI va semantik izlash uchun (chatbotlar, tavsiya tizimlari)

## PostgreSQL ni Ubuntu'ga o'rnatish

```bash
# apt dasturini yangilang va postgresql ni o'rnating
sudo apt update
sudo apt install postgresql postgresql-contrib

# Postgresql servis bo'lgani uchun uni
# doim ishga tushirish (keraksiz bo'lsa o'chirish kerak)
sudo service postgresql start

# Servisni tekshirish
sudo systemctl status postgresql

# postgres foydalanuvchisi sifatida serverga ulanish
sudo -u postgres psql

# Yoki umumiy foydalanuvchi yaratish
sudo -u postgres createuser --interactive
sudo -u postgres createdb test_db
```

## PostgreSQL bilan birinchi dastur

```sql
-- "Hello world!" dasturini psql orqali yuritish
SELECT 'Hello World!';

-- Natija:
--   ?column?
--   -------------
--   Hello World!
--   (1 row)

-- Bir nechta ma'lumotlarni chiqarish
SELECT 'PostgreSQL' as database_name, 
       version() as version,
       current_date as today;

-- Foydali komandalar:
-- \l - Database'lar ro'yxati
-- \c database_name - Database'ga ulanish
-- \dt - Jadval(lar)ni ko'rish
-- \q - Chiqish
```
