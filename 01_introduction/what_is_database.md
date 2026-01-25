# Ma’lumotlar Bazasi Nima?

## Tarixi

Avvallar odamlar ma’lumotlarni yodda saqlashgan. Keyinchalik ma'lumotni yo‘qotmaslik uchun qog‘ozga yozishni o‘ylab topishdi.  
Savdogarlar ro‘yxatlar tuzishdi, soliqchilar yozuvlar yuritishdi. Bu — ma’lumotlar bazasining dastlabki shakli edi.  
Biroq hamma narsa qo‘lda bajarilganligi sababli:

- qidirish qiyin edi,
- xatolar ko‘p bo‘lardi,
- yangilash juda sekin edi (chunki har safar qog‘ozga qaytadan yozish kerak edi).

### Raqamli fayllar davri (1950–60-yillar)

Kompyuterlar paydo bo‘lgach, ma’lumotlar qog‘ozdan raqamli fayllarga ko‘chirildi.  
Har bir dastur o‘z formatida fayl yaratardi (masalan: `mijozlar.txt`, `buyurtmalar.csv`).  
Muammo: bu fayllar bir-birini “tushunmasdi”, ma’lumotlar takrorlanishi va tartibsizlikka sabab bo‘lardi.  
Har bir fayl uchun alohida dasturiy logika yozish talab qilinardi.

### Daraxt va tarmoq modellari (1960-yillar)

IBM kompaniyasi 1960-yillarda **IMS** tizimini yaratdi. Unda ma’lumotlar daraxt (tree) shaklida saqlanardi.  
Keyinroq tarmoq (graph) modeli ham paydo bo‘ldi, lekin ularni boshqarish murakkab edi.  
Dasturchilar har safar kodni o‘zgartirib turishlari kerak bo‘lardi, shuning uchun soddaroq yechim zarur edi.

## Relational (Aloqaviy) Modelning kelishi (1970)

1970-yilda Edgar F. Codd ma’lumotlarni **jadval shaklida** saqlashni taklif qildi:

- Har bir jadvalda **ustunlar** (columns) va **satrlar** (rows) bo‘ladi.
- Jadval o‘rtasidagi bog‘lanishlar **kalitlar** (keys) orqali amalga oshiriladi.

Bu g‘oya butun sohani o‘zgartirdi. Shu model asosida quyidagi tizimlar yaratildi:  
**Oracle, MySQL, PostgreSQL, SQL Server**.

Relational ma’lumotlar bazalari ishonchli, aniq va izchil ma'lumot saqlashga mo‘ljallangan.  
Lekin katta hajmdagi yoki tez o‘zgaruvchan ma’lumotlar bilan ishlashda ba’zi cheklovlarga ega.

## Ma’lumotlar Bazasi Turlari

2000-yillarda internetning keng tarqalishi bilan ma’lumotlar hajmi keskin oshdi.  
Relational bazalar bunga yetarlicha tez javob bera olmadi. Shu sabab **NoSQL** (Not only SQL) tizimlari paydo bo‘ldi.

NoSQL bazalar:

- juda tez,
- moslashuvchan,
- turli ma’lumot formatlarini qo‘llab-quvvatlaydi.

### NoSQL turlari va misollari:

| Turi            | Misol      | Asosiy qo‘llanilishi                     |
|-----------------|------------|------------------------------------------|
| In-memory       | Redis      | Keshlash, tezkor ma’lumot olish          |
| Document        | MongoDB    | JSON/BJSON formatida ma’lumot saqlash    |
| Wide-column     | Cassandra  | Katta hajmdagi log va sensor ma’lumotlari|
| Graph           | Neo4j      | Tarmoqlar va bog‘lanishlarni tahlil qilish |

## Vektor Bazalar (AI davri)

So‘nggi yillarda sun’iy intellext tizimlari **ma’no asosida qidirish**ni talab qila boshladi:  
“Bu so‘z aynan shu so‘zmi?” emas, balki **“mazmun jihatdan o‘xshashmi?”**.

Bunda **vektor bazalar** (Pinecone, Milvus, Weaviate) yordam beradi:

- Ma’lumotlar raqamli fazodagi **vektorlar** (nuqtalar) sifatida saqlanadi.
- Masalan, “it” va “mushuk” so‘zlari o‘xshash ma’noga ega bo‘lganligi sababli ularning vektorlari yaqin joylashadi.
- AI chatbotlar, tavsiya tizimlari va semantik qidiruvda qo‘llaniladi.

## Hozirgi kunda qo‘llanilish

Ko‘plab kompaniyalar turli bazalarni birgalikda ishlatadi:

| Turi    | Maqsadi                                      |
|---------|----------------------------------------------|
| SQL     | Qat'iy qoidalar, bog‘lanishlar, tranzaksiyalar |
| NoSQL   | Tezlik, kengayuvchanlik, moslashuvchanlik      |
| Vektor  | AI, semantik qidirish, tavsiya tizimlari       |

---

# Ubuntu’ga PostgreSQL O‘rnatish

1. **Paketlar ro‘yxatini yangilang va PostgreSQL-ni o‘rnating:**
   ```bash
   sudo apt update
   sudo apt install postgresql postgresql-contrib
   ```

2. **PostgreSQL xizmatini ishga tushiring:**
   ```bash
   sudo service postgresql start
   ```
   - Agar kerak bo‘lsa, uni har doim ishlash holatida qoldirishingiz mumkin.

3. **PostgreSQL foydalanuvchisi sifatida serverga ulaning:**
   ```bash
   sudo -u postgres psql
   ```

---

# Birinchi Dastur: "Hello World!"

PostgreSQL ichida quyidagi so‘rovni yozing:

```sql
SELECT 'Hello World';
```

**Natija:**

```
?column?
-----------
 Hello World
(1 row)
```

Bu yerda:
- `SELECT` – ma’lumotlarni olish uchun SQL buyrug‘i,
- `'Hello World'` – chiqariladigan matn,
- `(1 row)` – bitta qator qaytarilganligini bildiradi.

---

### Keyingi mavzu: [Jadval Anatomiyasi](https://github.com/akarshiev/database-learning-notes/01_introduction/table_anatomy.md)
