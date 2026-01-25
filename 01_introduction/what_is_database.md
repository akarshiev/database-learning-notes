# Ma'lumotlar Bazasi Nima?

## Tarixi

### Dastlabki Davr
Avvallari insonlar ma'lumotlarni yodda saqlashgan, keyinchalik esa qog'ozga yozishni o'ylab topishgan. Savdogarlar ro'yxatlar tuzishgan, soliqchilar yozuvlar yuritishgan. Bu ma'lumotlar bazasining ilk shakli edi. Biroq bu jarayon qo'lda bajarilganligi sababli qidirish qiyin, xatolar ko'p va yangilash juda sekin edi.

### Raqamli Transformatsiya (1950-1960-yillar)
Kompyuterlarning paydo bo'lishi bilan ma'lumotlar qog'ozdan raqamli fayllarga ko'chirila boshlandi. Har bir dastur o'z maxsus formatida fayl yaratardi. Misol uchun, biri `mijozlar.txt` deb yozsa, ikkinchisi `buyurtmalar.csv` formatida yozardi. Bu esa ma'lumotlarning bir-birini "tushunmasligiga" olib keldi. Ma'lumotlar takrorlanib, tartibsiz holatga kelardi va har bir format uchun alohida logika yozish talab qilinardi.

### IBM IMS va Dastlabki Modellar (1960-yillar)
IBM kompaniyasi 1960-yillarda IMS (Information Management System) nomli tizimni yaratdi. Bu tizimda ma'lumotlar daraxt shaklida saqlanardi. Keyinchalik tarmoqli model ham paydo bo'ldi, ammo bu modellarni boshqarish juda murakkab edi va dasturchilarni har safar kodni o'zgartirishga majbur qilardi.

### Relational Modelning Yaratilishi (1970)
1970-yilda Edgar F. Codd ma'lumotlarni jadval shaklida saqlash g'oyasini taklif qildi. Ushbu modelda:
- Ma'lumotlar jadvallarda saqlanadi
- Har bir jadval ustunlar va satrlardan tashkil topadi
- Jadvalar o'zaro kalitlar orqali bog'lanadi

Bu g'oya butun ma'lumotlar bazasi sohasini tubdan o'zgartirdi va Oracle, MySQL, PostgreSQL, SQL Server kabi relatsion ma'lumotlar bazasi tizimlarining yaratilishiga sabab bo'ldi.

## Ma'lumotlar Bazasi Turlari

### Relational Databases (SQL)
Relatsion ma'lumotlar bazalari ma'lumotlarni jadval shaklida saqlaydi va SQL (Structured Query Language) yordamida boshqariladi.

**Xususiyatlari:**
- Qat'iy tuzilma (schema)
- ACID tamoyillariga amal qilish (Atomiklik, Izchillik, Izolyatsiya, Bardavomlik)
- Murakkab so'rovlar va join operatsiyalari
- Transaktsiyalar va ma'lumotlar yaxlitligi

**Misol:** PostgreSQL, MySQL, Oracle, SQL Server

### NoSQL Databases
NoSQL (Not Only SQL) tizimlari 2000-yillarda internetning rivojlanishi va ma'lumotlar hajmining keskin o'sishi natijasida paydo bo'ldi.

**Asosiy turlari:**

1. **Document Databases** (MongoDB)
   - Ma'lumotlarni JSON yoki BSON formatida saqlaydi
   - Moslashuvchan tuzilma

2. **Key-Value Stores** (Redis)
   - O'ta tezkor, asosan xotira ichida ishlaydi
   - Kesh va sessiya ma'lumotlari uchun

3. **Wide-Column Stores** (Cassandra)
   - Katta hajmdagi ma'lumotlar uchun
   - Sensor ma'lumotlari va log fayllari

4. **Graph Databases** (Neo4j)
   - Tarmoqlar va aloqalarni tahlil qilish
   - Ijtimoiy tarmoqlar, tavsiya tizimlari

### Vector Databases
So'nggi yillarda sun'iy intellektning rivojlanishi bilan vektor ma'lumotlar bazalari paydo bo'ldi.

**Xususiyatlari:**
- Ma'lumotlarni raqamli vektorlar shaklida saqlaydi
- Semantik qidiruv va o'xshashlik hisoblash
- AI chatbotlar va tavsiya tizimlari uchun

**Misol:** Pinecone, Milvus, Weaviate

Zamonaviy Ma'lumotlar Bazasi Ekotizimi
Bugungi kunda ko'plab kompaniyalar turli ma'lumotlar bazasi turlarini birgalikda ishlatishadi:
- SQL Bazalari - qat'iy ma'lumotlar yaxlitligi, murakkab bog'lanishlar va tranzaksiyalar uchun
- NoSQL Bazalari - tezkor ishlash va kengaytirilgan tizimlar uchun
- Vektor Bazalari - sun'iy intellekt va semantik qidiruv funksiyalari uchun
Har bir tur o'zining maxsus qo'llanish sohalariga ega va zamonaviy ilovalarda ular ko'pincha birgalikda ishlatiladi.

## PostgreSQL Ubuntu Linux'ga O'rnatish

### O'rnatish Qadamlari

1. **Apt paket menejerini yangilang:**
```bash
sudo apt update
```

2. PostgreSQL ni o'rnating:
```bash
sudo apt install postgresql postgresql-contrib
```

3. PostgreSQL servisini ishga tushiring:
```bash
sudo service postgresql start
```

4. PostgreSQL foydalanuvchisi sifatida ulaning:
```bash
sudo -u postgres psql
```

5. Dastlabki Dastur
PostgreSQL terminalida quyidagi so'rovni bajaring:
```sql
SELECT 'Hello World';
```
Natija:
```text
 ?column?
------------
 Hello World
 (1 row)
```

Keyingi mavzu: https://github.com/akarshiev/database_notes/01_introduction/table_anatomy.md
