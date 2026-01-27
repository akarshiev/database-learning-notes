# Jadval Anatomiyasi

Har qanday relyatsion ma'lumotlar bazasining "yuragi" bu — **Jadval (Table)**. Uni oddiy elektron jadval (Excel) kabi tasavvur qilish mumkin, lekin bazadagi jadvallar ancha aqlli va tartibga qat'iy bo'ysunadi.

## Jadval nima?

Jadvallar odatda bitta aniq mavzuga oid ma'lumotlarni saqlash uchun ishlatiladi. Bu ma'lumotlarni chalkashib ketishidan asraydi.

* **Customers** — faqat mijozlar.
* **Products** — faqat mahsulotlar.
* **Orders** — faqat buyurtmalar.

## Jadvalning asosiy komponentlari

Har bir jadval uchta ajralmas qismdan iborat:

### 1. Jadval nomi (Table Name)

Nomlashda bir nechta norasmiy qoidalar bor:

* **Ko'plikda bo'lishi:** `users`, `products` (chunki ichida ko'p ma'lumot bo'ladi).
* **Aniq va lo'nda:** `user_profiles` kabi underscore (_) bilan ajratilgan nomlar tavsiya etiladi.

### 2. Ustunlar (Columns)

Ustunlar jadvalning "skeleti" hisoblanadi. Ular qanday ma'lumot saqlanishini belgilab beradi.

* Har bir ustun ma'lum bir **data type** (tur)ga ega: matn, raqam, sana.
* Ustunlarda cheklovlar (**constraints**) bo'lishi mumkin (masalan: "bu joy bo'sh qolmasin").

### 3. Satrlar (Rows)

Satrlar — bu jadvaldagi aniq bir obyekt haqidagi ma'lumot. Masalan, "Mijozlar" jadvalidagi bitta satr — bu bitta tirik insonning barcha ma'lumotlari.

---

## Muhim tushunchalar

Jadvalni shunchaki ma'lumotlar to'plami emas, balki "professional baza" qiladigan elementlar:

### Asosiy kalit (Primary Key)

Bu jadvaldagi har bir satrning "pasport seriyasi".

* U yagona (unique) bo'lishi shart.
* Bo'sh (NULL) bo'lishi mumkin emas.
* Odatda `id` deb nomlanadi.

### ⛓ Bog'lanishlar (Relationships)

Jadvallar bir-biri bilan "gaplasha oladi". Masalan, `orders` jadvalidagi `user_id` ustuni orqali biz qaysi mijoz buyurtma berganini bilib olamiz. Bu **Foreign Key** (Tashqi kalit) deb ataladi.

### Normalizatsiya

Bu ma'lumotlarni mantiqiy bo'laklarga bo'lish san'ati. Maqsad — bir xil ma'lumotni ikki marta yozmaslik va bazani ortiqcha yukdan xalos qilish.

---

## Haqiqiy hayotdan misol: Onlayn Do'kon

Keling, kichik bir do'kon bazasini ko'z oldimizga keltiramiz:

| Table Name | Nima saqlaydi? |
| --- | --- |
| **Users** | Ism, email, parol |
| **Products** | Nom, narx, ombordagi qoldiq |
| **Categories** | Texnika, kiyim-kechak, kitoblar |
| **Orders** | Qaysi foydalanuvchi, qachon, nima sotib oldi |

---

## Xulosa

Jadval — ma'lumotlar bazasining qurilish blokidir. Agar jadval to'g'ri loyihalansa (to'g'ri nomlansa, ustun turlari aniq bo'lsa va Primary Key qo'yilsa), qolgan ishlar (qidiruv, yangilash) juda oson ko'chadi.

**Navbatdagi mavzu:** Ma'lumot turlari (Data Types) — qaysi ustunga nima yozish mumkinligi haqida gaplashamiz.

---

**O'rganishda davom etamiz**
