# PostgreSQL handbook / PostgreSQL bo'yicha qaydlar

**UZ** Kutubxonaning 27-raqamli kitobi kimning qo'lida? Javobni topish uchun avval kitob, a'zo va kitob olish holatini alohida saqlaymiz. Keyin ularni bitta so'rovda bog'laymiz. Shu misol orqali jadval tuzishdan boshlab ma'lumotni tiklash va katta hajmda o'qishgacha boramiz.

**EN** Who has library book 27? First record the book, the member and the loan as separate facts. Then join them to answer the question. Follow the same records through schema design, reporting, recovery and scaling.

[O'zbekcha o'qish](https://akarshiev.github.io/database-learning-notes/index.html) · [Read in English](https://akarshiev.github.io/database-learning-notes/en.html)

## Contents / Mundarija

| | Topic / Mavzu | What you can check / Amaliy natija |
|---|---|---|
| 1 | [First connection / Birinchi ulanish](#start) | Open a practice database / Mashq bazasini ochish |
| 2 | [Tables, types and keys / Jadval, tur va kalit](#model) | Model a library / Kutubxona modelini tuzish |
| 3 | [CRUD and filtering / Ma'lumot bilan ishlash](#crud) | Find the open loan / Qaytarilmagan kitobni topish |
| 4 | [Joins and reports / Jadvallarni bog'lash va hisobot](#reports) | Include members with zero loans / Kitob olmagan a'zolarni ham chiqarish |
| 5 | [Schema changes / Jadval tuzilishini o'zgartirish](#change) | Compare DELETE and TRUNCATE / ID bilan nima bo'lishini ko'rish |
| 6 | [Query plans and indexes / So'rov qanday bajariladi?](#plans) | Read a plan / Qidiruv yo'lini tekshirish |
| 7 | [Transactions and access / Birgalikda yozish va ruxsatlar](#transactions) | Undo a return and test a reader role / Qaytarishni bekor qilish va o'qish huquqini tekshirish |
| 8 | [Backup and recovery / Nusxadan tiklash](#backup) | Restore into a fresh database / Nusxani alohida bazada ochish |
| 9 | [Scaling reads and writes / Yuklama oshganda](#scale) | Refresh a report and route rows / Hisobotni yangilash va qatorlarni taqsimlash |
| 10 | [Storage and workload / Ma'lumot diskda qanday saqlanadi?](#storage) | Choose row or column storage / Saqlash usulini tanlash |
| 11 | [Fake datasets and psql / Mashq ma'lumoti va psql](#data) | Generate or import 27 rows / 27 ta qator yaratish yoki fayldan olish |
| 12 | [Practice / Mustaqil mashqlar](#practice) | Library design and payroll analysis / Kutubxona tuzish va maoshlarni tahlil qilish |

<a id="start"></a>

## 1. First connection / Birinchi ulanish

**UZ** *Database* - birga saqlanadigan ma'lumotlar to'plami. PostgreSQL shu ma'lumotlarni yozadi, qidiradi va kim ularni o'zgartira olishini tekshiradi. PostgreSQL - *relational database* tizimi. Unda ma'lumot jadvallarda turadi. SQL - bazaga buyruq yoki so'rov yozish tili. Terminalda bu buyruqlarni yuborish uchun `psql` ishlatamiz.

**EN** A database holds related records. PostgreSQL is a relational database system that stores those records in tables, executes SQL and enforces access rules. `psql` is its interactive terminal client. Other data models suit different questions. A key-value store can look up a session by ID, a document store can retrieve a whole catalog entry, and a graph database can follow several links between people.

**UZ** Boshqa modellar ham bor. *Key-value store* kalit orqali bitta qiymatni topadi, masalan, ID orqali session'ni. *Document store* katalogdagi mahsulotni xususiyatlari bilan bitta hujjat qilib saqlaydi. *Graph database* odamlar o'rtasidagi aloqalarni ketma-ket kuzatishga mos.

### Database families / Qaysi model qachon qulay?

| Model | Example question / Misol | Design cost / Nimani hisobga olish kerak? |
|---|---|---|
| Relational | Which member borrowed copy 27? / 27-nusxani qaysi a'zo olgan? | Keys and joins connect facts across tables. / Kalit va join orqali jadvallardagi ma'lumotni bog'laysiz. |
| Key-value | Is session 27 active? / 27-session hali ochiqmi? | Fast lookup by a known key. Other searches need another structure. / Kalit ma'lum bo'lsa, qiymatni topish oson. Boshqa qidiruvlarga alohida tuzilma kerak. |
| Document | What fields describe this edition? / Bu nashrning qanday xususiyatlari bor? | Embedding simplifies reading one item. Repeated author details need coordinated updates. / Bitta hujjatni o'qish qulay. Muallif takror yozilsa, o'zgarishni har nusxaga yetkazish kerak. |
| Graph | Which authors share collaborators within two steps? / Ikki qadamda qaysi mualliflarni umumiy hamkor bog'laydi? | Model people as nodes and collaborations as edges. / Odamlarni tugun, hamkorlikni ular orasidagi aloqa qilib saqlaysiz. |
| Wide-column | What happened in branch 27 today? / Bugun 27-filialda qanday hodisalar bo'ldi? | Choose a partition key for the expected reads. / Yozuvlarni qaysi kalit bo'yicha o'qishingizga qarab taqsimlaysiz. |

**UZ** Ishlayotgan PostgreSQL server, client dasturlari va baza yaratish huquqi kerak. Terminalda quyidagi ikki buyruqni bajaring. SQL bloklarini shu yangi bazada, bitta `psql` ulanishida yuqoridan pastga bajaring. 8-bo'limdagi terminal buyruqlarini ikkinchi terminalda ishlating. Takrorlash uchun boshqa bo'sh baza oching. [PostgreSQL o'rnatish](https://www.postgresql.org/download/)

**EN** Start with a running PostgreSQL server, its client tools and a role allowed to create a database. Run these commands in your shell. Work through the SQL blocks in order in the same session. Use a second terminal for the backup exercise. Start a fresh practice database for each run. [Install PostgreSQL](https://www.postgresql.org/download/)

```sh
createdb library_27
psql -X -v ON_ERROR_STOP=1 -d library_27
```

```sql
SELECT current_database() AS database_name, 27 AS book_id;
```

<a id="model"></a>

## 2. Tables, types and keys / Jadval, tur va kalit

**UZ** *Table* - jadval, *row* - undagi bitta yozuv, *column* - yozuvning bitta xususiyati. Bizda har bir kitob nusxasining o'z raqami bor. *Primary key* shu raqam orqali bitta qatorni ajratadi. *Foreign key* boshqa jadvaldagi mavjud yozuvga ishora qiladi. Kim qaysi nusxani qachon olganini `loans` jadvalida saqlaymiz. Bitta a'zoga ko'p loan to'g'ri keladi (*one-to-many*). Vaqt o'tishi bilan ko'p a'zo ko'p kitob oladi (*many-to-many*). Agar har a'zoga bittadan profil kerak bo'lsa, profil jadvalida a'zo ID'sini ham primary key, ham foreign key qilamiz (*one-to-one*).

**EN** Each row in `books` represents one physical copy. A primary key identifies a row. A foreign key links it to an existing row. One member can have many loans. Over time a book can be borrowed by many members. The loans table records that many-to-many relationship and the dates of each exchange. For a one-to-one member profile, use the member ID as both the profile's primary key and a foreign key to members.

![Library records / Kutubxona yozuvlari](docs/assets/library.png)

**UZ** *Data type* ustun qanday qiymat qabul qilishini belgilaydi. *Constraint* - yozishda baza tekshiradigan qoida. Masalan, qaytarish sanasi olish sanasidan oldin bo'la olmaydi. `NULL` qiymat berilmaganini bildiradi. Masalan, `CHECK` sharti noma'lum natija bersa ham qator qabul qilinadi. Bu modelda bo'sh qaytarish sanasi kitob hali o'quvchida ekanini anglatadi.

**EN** Choose types before adding constraints. A type controls what a column can hold. A constraint enforces a rule about those values. A missing return date (`NULL`) represents an open loan. Separate `NOT NULL` constraints make the two IDs and the borrowing date mandatory.

| PostgreSQL type | Example / Misol | Use / Vazifa |
|---|---|---|
| `integer`, `bigint` | `27` | Whole counts or IDs / Butun son yoki ID |
| `numeric(8,2)`, `real` | `27.50` | Exact decimal for a fee, approximate float for a measurement / To'lovga aniq kasr, o'lchovga taqribiy kasr |
| `text`, `varchar(n)`, `char(n)` | `'SQL'` | Text, limited length, fixed padded length / Matn, uzunligi cheklangan matn, bo'sh joy bilan to'ldiriladigan matn |
| `date`, `timestamptz`, `interval` | `DATE '2026-01-27'` | Calendar day, instant, duration / Kalendar kuni, vaqt nuqtasi, davomiylik |
| `boolean`, `uuid`, `jsonb` | `true` | Flag, identifier, structured document / Belgi, identifikator, tuzilmali hujjat |

```sql
CREATE TABLE members (
    member_id integer PRIMARY KEY,
    name text NOT NULL,
    email text NOT NULL UNIQUE
);

CREATE TABLE books (
    book_id integer PRIMARY KEY,
    title text NOT NULL
);

CREATE TABLE loans (
    loan_id integer PRIMARY KEY,
    member_id integer NOT NULL REFERENCES members ON DELETE RESTRICT,
    book_id integer NOT NULL REFERENCES books ON DELETE RESTRICT,
    borrowed_on date NOT NULL DEFAULT CURRENT_DATE,
    returned_on date,
    CHECK (returned_on >= borrowed_on)
);

CREATE UNIQUE INDEX loans_one_open_per_book
    ON loans (book_id) WHERE returned_on IS NULL;
```

**UZ** `UNIQUE` bir xil email qayta yozilishini to'sadi. `DEFAULT` ustun ko'rsatilmaganda qiymat beradi. *Index* qidirishga yordam beradigan alohida tuzilma. Bu yerdagi unique index har bir nusxa uchun ko'pi bilan bitta ochiq loan bo'lishini tekshiradi. Yopilgan loan'lar tarixda qoladi. `RESTRICT` tarixi bor a'zoni o'chirishni to'sadi. `CASCADE` tanlansa, unga bog'liq qatorlar ham o'chadi. `SET NULL` uchun ustun bo'sh qiymat qabul qilishi kerak.

**EN** The partial unique index enforces one open loan per copy, including when two librarians lend it at the same time. Closed loans can share the same book ID. Choose foreign key actions to match the life of the record. `RESTRICT` preserves referenced history. `CASCADE` removes dependent rows. `SET NULL` clears an optional reference. `SET DEFAULT` needs a valid replacement. The default action is `NO ACTION`, whose check can be postponed if the constraint is declared deferrable.

<a id="crud"></a>

## 3. CRUD and filtering / Ma'lumot bilan ishlash

**UZ** *CRUD* to'rt ishni anglatadi: qo'shish, o'qish, yangilash va o'chirish. Avval a'zo va kitoblarni yozing. Shunda `loans` ichidagi ID'lar mavjud qatorlarga ishora qiladi.

**EN** CRUD stands for create, read, update and delete. Insert the parent records before their loans so each reference resolves. Keeping one member with no loans gives us a way to check our reports later.

```sql
INSERT INTO members (member_id, name, email) VALUES
    (27, 'Laylo', 'laylo@example.test'),
    (28, 'Aziz',  'aziz@example.test'),
    (29, 'Lola',  'lola@example.test');

INSERT INTO books (book_id, title) VALUES
    (27, 'SQL Field Notes'), (28, 'Query Plans'), (29, 'Data Models');

INSERT INTO loans (loan_id, member_id, book_id, borrowed_on, returned_on) VALUES
    (101, 27, 27, DATE '2026-01-01', DATE '2026-01-10'),
    (102, 27, 28, DATE '2026-01-27', NULL),
    (103, 28, 27, DATE '2026-01-27', NULL);
```

```sql
SELECT m.name, b.title, l.borrowed_on
FROM loans AS l
JOIN members AS m ON m.member_id = l.member_id
JOIN books AS b ON b.book_id = l.book_id
WHERE l.book_id = 27 AND l.returned_on IS NULL;
```

**UZ** Javob - `Aziz | SQL Field Notes | 2026-01-27`. Laylo ham shu nusxani olgan, lekin 10-yanvarda qaytargan. `WHERE` qatorni shart bo'yicha tanlaydi. Bo'sh sanani `IS NULL` bilan topasiz. `AS` jadval yoki ustunga so'rov ichida qisqa nom beradi.

**EN** The result is Aziz, the title and January 27. Laylo's earlier loan has a return date, so the filter skips it. Use `IN` to match any listed value, `BETWEEN` for an inclusive range and `LIKE 'L%'` for names starting with L. A unique ordering makes pagination predictable.

```sql
SELECT name FROM members
WHERE name LIKE 'L%' AND member_id BETWEEN 27 AND 29
ORDER BY member_id LIMIT 1 OFFSET 1;

SELECT DISTINCT book_id FROM loans
WHERE member_id IN (27, 28) ORDER BY book_id;
```

**UZ** Birinchi so'rov L bilan boshlangan ismlarni ID bo'yicha tartiblaydi. `OFFSET 1` birinchisini o'tkazib yuboradi, `LIMIT 1` keyingisini oladi. Natija - Lola. Ikkinchi so'rovda `DISTINCT` takrorlangan kitob raqamlarini bir marta chiqaradi: 27 va 28.

**EN** To try an edit, give a temporary catalog entry its own ID. `RETURNING` shows the row actually changed. The final delete targets that same entry.

```sql
INSERT INTO books (book_id, title) VALUES (30, 'Working title');
UPDATE books SET title = 'SQL Workbook' WHERE book_id = 30 RETURNING title;
DELETE FROM books WHERE book_id = 30 RETURNING book_id;
```

**UZ** 30-raqamli kitobga vaqtincha nom berdik. `UPDATE` uning nomini o'zgartirdi. `DELETE` o'sha yozuvni o'chirdi. `RETURNING` orqali qaysi qator o'zgarganini darhol ko'rasiz.

<a id="reports"></a>

## 4. Joins and reports / Jadvallarni bog'lash va hisobot

**UZ** *Join* ikki jadvalning mos qatorlarini bog'laydi. `INNER JOIN` bilan faqat kitob olgan a'zolar chiqadi. Kutubxonachi hali kitob olmagan a'zolarni ham sanamoqchi. Shuning uchun `members` jadvalidan boshlaymiz va `LEFT JOIN` ishlatamiz. `COUNT(l.loan_id)` faqat mavjud loan'larni sanaydi.

**EN** A left join keeps a member even when no loan matches. Count a loan column because the unmatched member still contributes one output row to `COUNT(*)`. An aggregate summarizes a group. `WHERE` filters input rows and `HAVING` filters completed groups.

```sql
SELECT m.name, COUNT(l.loan_id) AS loans
FROM members AS m LEFT JOIN loans AS l USING (member_id)
GROUP BY m.member_id, m.name
ORDER BY m.member_id;
```

| Member / A'zo | Loans / Olingan kitoblar soni |
|---|---:|
| Laylo | 2 |
| Aziz | 1 |
| Lola | 0 |

```sql
SELECT member_id, COUNT(*) AS loans
FROM loans GROUP BY member_id HAVING COUNT(*) >= 2;

SELECT member_id, COUNT(*) AS loans
FROM loans GROUP BY ROLLUP (member_id)
ORDER BY member_id NULLS LAST;
```

**UZ** Birinchi hisobotda faqat 27-raqamli a'zo qoladi. Ikkinchisida `ROLLUP` eng oxiriga umumiy sonni (3) qo'shadi. `SUM` yig'indini, `AVG` o'rtachani, `MIN` va `MAX` chegaralarni hisoblaydi. Ikki mezonda `ROLLUP(a,b)` ierarxik jami beradi, `CUBE(a,b)` har bir mezon bo'yicha ham jami chiqaradi. `GROUPING SETS` bilan kerakli guruhlarni o'zingiz tanlaysiz.

**EN** Member 27 is the only group with two loans. The rollup adds a grand total of three. For two dimensions, rollup gives hierarchical subtotals, cube includes all combinations, and grouping sets let you choose the subtotals explicitly.

**UZ** *Subquery* - boshqa so'rov ichidagi so'rov. Kitobning birorta loan'i bormi? `NOT EXISTS` bilan javobi yo'q kitoblarni topamiz. `EXCEPT` ham ikki ro'yxatning farqini chiqaradi. `UNION` ro'yxatlarni birlashtiradi va takrorni olib tashlaydi, `UNION ALL` takrorni saqlaydi, `INTERSECT` ikkala ro'yxatda borini oladi.

**EN** Ask the same question two ways. The correlated subquery looks for a loan for the current book. Set difference subtracts every borrowed ID from the catalog. Both return only book 29.

```sql
SELECT b.book_id FROM books AS b
WHERE NOT EXISTS (SELECT 1 FROM loans AS l WHERE l.book_id = b.book_id);

SELECT book_id FROM books EXCEPT SELECT book_id FROM loans;
```

**UZ** *Normalization* - har bir faktni o'z joyida saqlash. Layloning ismi o'zgarsa, bitta `members` qatorini yangilaymiz. *Denormalization* o'qishni yengillashtirish uchun ayrim ma'lumotni takroran saqlaydi. Masalan, tayyor hisobotdagi loan sonini saqlasak, uni qachon yangilashni ham belgilashimiz kerak.

**EN** Normalization gives each fact a home. A member's current name depends on the member ID, while the borrowing date depends on the loan ID. Denormalization stores selected results again for faster reads. Section 9 shows how a stored report can fall behind the underlying records.

<a id="change"></a>

## 5. Schema changes / Jadval tuzilishini o'zgartirish

**UZ** *Schema* jadval, ustun va ulardagi qoidalar tuzilishini anglatadi. Shu tuzilishni bir holatdan boshqasiga o'tkazish *migration* deyiladi. Masalan, eski kitoblarda tokcha raqami yo'q. Avval yangi ustun qo'shamiz, eski qatorlarni to'ldiramiz, keyin qiymatni majburiy qilamiz.

**EN** To add a required shelf number to an existing catalog, add the column, populate existing rows, then make it mandatory. Set a default for future inserts. In a busy system, coordinate the migration with application writes and account for locks while the table changes.

```sql
ALTER TABLE books ADD COLUMN shelf integer;
UPDATE books SET shelf = 27;
ALTER TABLE books ALTER COLUMN shelf SET DEFAULT 27;
ALTER TABLE books ALTER COLUMN shelf SET NOT NULL;
ALTER TABLE books RENAME COLUMN shelf TO shelf_no;
SELECT book_id, shelf_no FROM books ORDER BY book_id;
```

**UZ** Mavjud foreign key qoidasini almashtirish ham migration hisoblanadi. Quyida bo'sh mashq jadvaliga qoida qo'shamiz. Unga ulangan 27-raqamli a'zo o'chsa, qayddagi ID bo'shaydi. `ROLLBACK` mashqdagi jadval va o'zgarishlarni bekor qiladi. `ON UPDATE` bilan kalit yangilangandagi amal ham belgilanadi.

**EN** To change a foreign key action, drop the named constraint and add its replacement in one transaction. The optional member reference below allows a note to survive deletion of its member. The example rolls back the schema edit. For updates to a referenced key, specify an ON UPDATE action.

```sql
BEGIN;
CREATE TEMP TABLE reading_notes (
    note_id integer PRIMARY KEY,
    member_id integer
);
-- Use a separate temporary parent for the migration exercise.
CREATE TEMP TABLE reading_members (id integer PRIMARY KEY);
INSERT INTO reading_members VALUES (27);
ALTER TABLE reading_notes ADD CONSTRAINT note_member
    FOREIGN KEY (member_id) REFERENCES reading_members ON DELETE RESTRICT;
INSERT INTO reading_notes VALUES (1, 27);
ALTER TABLE reading_notes DROP CONSTRAINT note_member;
ALTER TABLE reading_notes ADD CONSTRAINT note_member
    FOREIGN KEY (member_id) REFERENCES reading_members ON DELETE SET NULL;
DELETE FROM reading_members WHERE id = 27;
SELECT note_id, member_id IS NULL AS member_cleared FROM reading_notes;
ROLLBACK;
```

**UZ** `DELETE` tanlangan qatorlarni o'chiradi. `TRUNCATE` butun jadvalni bo'shatadi va kuchli lock oladi. *Identity* yangi qator uchun raqam ajratadi. Quyidagi vaqtinchalik jadval ulanish tugaguncha yashaydi. Har bir `INSERT` qanday ID qaytarishini oldindan aytib ko'ring.

**EN** Both operations keep the table definition. PostgreSQL logs a truncate and can roll it back. By default it also keeps the identity sequence advancing. Explicitly request a restart to reuse the starting value. `DROP TABLE` removes the table definition as well.

```sql
CREATE TEMP TABLE import_queue (
    id integer GENERATED ALWAYS AS IDENTITY (START WITH 27),
    title text
);
INSERT INTO import_queue (title) VALUES ('A') RETURNING id;
DELETE FROM import_queue WHERE id = 27;
INSERT INTO import_queue (title) VALUES ('B') RETURNING id;
TRUNCATE import_queue CONTINUE IDENTITY;
INSERT INTO import_queue (title) VALUES ('C') RETURNING id;
TRUNCATE import_queue RESTART IDENTITY;
INSERT INTO import_queue (title) VALUES ('D') RETURNING id;
```

**UZ** Ketma-ket ID'lar: `27, 28, 29, 27`.

**EN** Returned IDs: `27, 28, 29, 27`.

<a id="plans"></a>

## 6. Query plans and indexes / So'rov qanday bajariladi?

**UZ** PostgreSQL SQL matnini o'qiydi, nomlar va turlarni tekshiradi, so'ng bajarish yo'lini tanlaydi. Bu yo'l *query plan* deyiladi. *Index* - kerakli qatorlarni tezroq topish uchun alohida saqlanadigan tuzilma. A'zoning eng so'nggi kitoblarini izlaganda avval a'zo ID'si, keyin sana kerak. Ularni shu tartibda bitta index'ga joylaymiz.

**EN** A query passes through parsing, analysis, rewriting, planning and execution. A B-tree index can support equality, range and ordered lookups. This composite index starts with the equality key, then matches the requested ordering. The final ID breaks ties on the same day. Each extra index also adds storage and write work.

```sql
CREATE INDEX loans_member_history
    ON loans (member_id, borrowed_on DESC, loan_id DESC);
ANALYZE loans;

EXPLAIN (ANALYZE, BUFFERS)
SELECT loan_id, borrowed_on FROM loans
WHERE member_id = 27 ORDER BY borrowed_on DESC, loan_id DESC LIMIT 2;
```

**UZ** `ANALYZE loans` ma'lumot taqsimoti haqidagi statistikani yangilaydi. `EXPLAIN` reja va taxminni ko'rsatadi. `EXPLAIN ANALYZE` so'rovni bajarib, haqiqiy qatorlar soni va vaqtni ham o'lchaydi. Uch qatorli jadvalda *Seq Scan*, ya'ni jadvalni boshidan o'qish, arzon chiqishi tabiiy. `Buffers` qismida nechta blok o'qilgani yoki xotiradan topilganini ko'rasiz.

**EN** Compare estimated rows with actual rows at the scan. Read `loops` alongside per-loop row counts. A sequential scan on three rows can be cheaper than using the index. On a larger table, a parallel plan may split work among workers and combine it at `Gather` or `Gather Merge`. Worker startup costs matter on short queries. GIN can index elements in arrays or documents. BRIN summarizes page ranges and is useful when values track physical row order. [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)

**UZ** Katta jadvalni bir nechta *worker* parallel o'qishi mumkin. `Gather` natijalarni yig'adi. Qisqa so'rovda worker'larni ishga tushirishning o'zi vaqt oladi. JSON yoki array ichidan qidirishda GIN, qiymatlar diskdagi tartibga yaqin bo'lganda esa bloklar guruhini qisqacha tavsiflaydigan BRIN foyda berishi mumkin.

### Inside a B-tree / B-tree ichida qidirish

![B-tree lookup for 27 / B-tree ichida 27-ni topish](docs/assets/btree.png)

**UZ** *B-tree* tartiblangan kalitlarni sahifalarga joylaydi. Chizmada 27-ni izlaymiz. Yuqoridagi *root* sahifasida 20 va 40 chegara bo'lib turibdi. 27 shu ikkisi orasida, shuning uchun o'rtadagi *leaf* sahifasiga tushamiz. Undagi yozuv jadval qatorining manzilini beradi. 27 dan 45 gacha bo'lgan qiymatlar kerak bo'lsa, shu yerdan keyingi leaf'ga o'tish mumkin.

**EN** Start at the root. Its separator keys route 27 to the middle leaf, where an index entry points to a heap tuple. For a range ending at 45, continue along adjacent leaves. A large tree can have several internal levels. Inserting into a full page may split it and update its parent. The drawing uses three leaves so you can trace the lookup by hand. [PostgreSQL B-tree implementation](https://www.postgresql.org/docs/current/btree.html)

<a id="transactions"></a>

## 7. Transactions and access / Birgalikda yozish va ruxsatlar

**UZ** *Transaction* birga tasdiqlanadigan amallar guruhi. 27-raqamli kitobni qaytarilgan deb belgiladik. Keyin xatoni payqadik. `ROLLBACK` o'zgarishni bekor qiladi. `COMMIT` uni saqlaydi.

**EN** Within the transaction the librarian sees the tentative return date. After rollback the loan is open again. On competing updates to the same row, one writer may wait. The condition on `returned_on` also prevents overwriting a completed return.

```sql
BEGIN;
UPDATE loans SET returned_on = DATE '2026-02-01'
WHERE book_id = 27 AND returned_on IS NULL RETURNING loan_id, returned_on;
ROLLBACK;
SELECT loan_id FROM loans WHERE book_id = 27 AND returned_on IS NULL;
```

| ACID property | Meaning in the library / Kutubxonadagi ma'nosi |
|---|---|
| Atomicity | A batch of edits commits together / Bir guruh o'zgarish birga saqlanadi |
| Consistency | Committed data respects the declared rules / Saqlangan yozuvlar belgilangan qoidalarga mos keladi |
| Isolation | A reader sees a snapshot governed by the isolation level / O'quvchiga qaysi holat ko'rinishini isolation level belgilaydi |
| Durability | A normally committed return survives a server restart / Odatdagi ishonchli sozlamalarda tasdiqlangan qaytarish server qayta ishga tushganda ham saqlanadi |

**UZ** *Snapshot* - so'rovga ko'rinadigan ma'lumot holati. PostgreSQL odatda `READ COMMITTED` rejimida har bir so'rov boshida yangi snapshot oladi. Shuning uchun bitta transaction ichidagi ikki so'rov o'rtasida boshqa kutubxonachining tasdiqlangan yozuvi paydo bo'lishi mumkin. `SERIALIZABLE` rejimida to'qnashuv tufayli bekor bo'lgan transaction'ni dastur boshidan takrorlaydi.

**EN** At the default Read Committed level each statement sees a fresh snapshot. Repeatable Read uses one transaction snapshot for successive reads. At Serializable, retry the whole transaction on a serialization failure. Keep transactions short so other sessions spend less time waiting.

### A transfer of 27 / 27 birlik o'tkazish

**UZ** Ikki hisob oching. Birinchisida 100, ikkinchisida 10 birlik bor. 27 birlik o'tkazganda birinchi hisobdan ayiramiz va ikkinchisiga qo'shamiz. Ikkala qator mavjudligini bilamiz. Quyida bitta transaction ichida ikkala qoldiqni yangilaymiz. `CHECK` qoldiq manfiy bo'lishiga yo'l qo'ymaydi.

**EN** The fixture has both accounts. A single transaction transfers 27 and commits both updates. In an application, verify that both account IDs matched, abort on a missing account or insufficient funds, and lock accounts in a consistent order. An isolation level determines what concurrent readers and writers can observe.

```sql
CREATE TEMP TABLE accounts (
    id integer PRIMARY KEY,
    balance integer NOT NULL CHECK (balance >= 0)
);
INSERT INTO accounts VALUES (1, 100), (2, 10);
BEGIN;
UPDATE accounts SET balance = balance - 27 WHERE id = 1;
UPDATE accounts SET balance = balance + 27 WHERE id = 2;
COMMIT;
SELECT id, balance FROM accounts ORDER BY id;
```

**UZ** Natijada qoldiqlar 73 va 37, jami yana 110. Ikkinchi amal xato bersa, transaction'ni bekor qilasiz. O'tkazma haqidagi tasdiqni client'ga muvaffaqiyatli `COMMIT`dan keyin yuboring.

**EN** The balances are 73 and 37, still totaling 110. If the credit fails, roll back the transaction. Acknowledge a successful transfer to the client after commit.

### Permissions and parameters / Ruxsat va parametrlar

**UZ** *Role* - ruxsat beriladigan foydalanuvchi yoki guruh. Quyidagi ixtiyoriy mashq uchun lokal test serverida `CREATEROLE` huquqi va `books` jadvaliga egalik kerak. Vaqtinchalik ruxsat beramiz, o'qish va o'zgartirish huquqlarini tekshiramiz, so'ng hammasini bekor qilamiz. Natija `true | false`: role kitoblar jadvalini o'qiy oladi, uni o'zgartirish huquqi yo'q.

**EN** Run this optional block as the table owner with permission to create roles, on a practice cluster with the role name available. In the fresh database the result is `true | false`. Rollback removes the role and its grant.

```sql
BEGIN;
CREATE ROLE library_reader_27 NOLOGIN;
GRANT SELECT ON books TO library_reader_27;
SELECT has_table_privilege('library_reader_27', 'books', 'SELECT') AS can_read,
       has_table_privilege('library_reader_27', 'books', 'UPDATE') AS can_edit;
ROLLBACK;
```

**UZ** O'quvchi kiritgan qiymatni SQL matniga qo'shib yozish xatarli. *Parameterized query* so'rov bilan qiymatni alohida uzatadi. Quyida `$1` kitob ID'si uchun joy. Dasturda ham database driver'ning parametr uzatish funksiyasidan foydalaning.

**EN** Bind user values separately from the statement through the database driver. Here PostgreSQL's prepared statement accepts an integer and returns the matching title. For a user-selected sort column, map choices to a short list of known column names. [OWASP SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

```sql
PREPARE book_title(integer) AS SELECT title FROM books WHERE book_id = $1;
EXECUTE book_title(27);
DEALLOCATE book_title;
```

### SQL injection prevention / SQL injection'dan himoya

**UZ** Ism ichidagi apostrof oddiy ma'lumot. Masalan, `O'Neil` ismini qidirishda ham so'rovning tuzilishi o'zgarmasligi kerak. Java'da `PreparedStatement` ichidagi `?` parametr o'rnini bildiradi. `setString` ismni qiymat sifatida uzatadi. Ism uzunligini tekshirish forma uchun foydali. Baza bilan ishlaganda parametrni alohida uzatish baribir kerak.

**EN** This JDBC method accepts an open connection and a member name, including names such as `O'Neil`. It selects only the fields needed for the result. The driver binds the value separately. For a dynamic sort order, select the SQL fragment from a fixed map of permitted choices. Give the search endpoint a role with only the reads it needs. [OWASP prevention guide](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

```java
static List<Integer> findMemberIds(Connection db, String name) throws SQLException {
    var ids = new ArrayList<Integer>();
    String sql = "SELECT member_id FROM members WHERE name = ? ORDER BY member_id";
    try (PreparedStatement query = db.prepareStatement(sql)) {
        query.setString(1, name);
        try (ResultSet rows = query.executeQuery()) {
            while (rows.next()) {
                ids.add(rows.getInt("member_id"));
            }
        }
    }
    return ids;
}
```

<a id="backup"></a>

## 8. Backup and recovery / Nusxadan tiklash

**UZ** *Backup* - keyin tiklash uchun olingan nusxa. `pg_dump` bilan bazani arxivga yozing. *Restore* - shu nusxani qayta ochish. Ikkinchi terminalda bo'sh papkadan boshlang. Yangi bazaga tiklab, qaysi kitob kimda ekanini tekshiring. Asl bazadagi `psql` ulanishini keyingi mashqlar uchun ochiq qoldiring.

**EN** In another shell, use an empty working directory and a fresh restore database. A custom-format dump contains the database's schema and data. Cluster-wide roles require separate handling. Validate the restore by reading a meaningful record, and time the exercise to estimate recovery time.

```sh
pg_dump -Fc -d library_27 -f library_27.dump
createdb library_27_restore
pg_restore --exit-on-error -d library_27_restore library_27.dump
psql -X -d library_27_restore -c "SELECT member_id FROM loans WHERE book_id = 27 AND returned_on IS NULL"
```

**UZ** Tiklangan bazada javob `28`, ya'ni Aziz. *RPO* - uzilish paytida qancha vaqtlik ma'lumotni yo'qotishga yo'l qo'yilishi. *RTO* - xizmat qancha vaqt ichida tiklanishi kerakligi. Aniq bir vaqtga qaytish uchun PostgreSQL'da boshlang'ich fizik nusxa va uzluksiz arxivlangan WAL, ya'ni o'zgarishlar jurnali kerak.

**EN** The restored answer is member 28. RPO sets the acceptable data-loss window. RTO sets the recovery-time target. Point-in-time recovery requires a physical base backup and a continuous series of archived write-ahead log (WAL) records through the target time. [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup.html)

### Write-ahead logging / WAL va crash recovery

![WAL flush and checkpoint / WAL yozilishi va checkpoint](docs/assets/wal.png)

**UZ** Kutubxonachi kitobni qaytarilgan deb belgiladi. PostgreSQL xotirada jadval sahifasini o'zgartiradi va WAL uchun yozuv hosil qiladi. Muhim tartib diskka yozishda: o'zgargan sahifa data file'ga chiqishidan oldin unga tegishli WAL diskka yetgan bo'lishi kerak. Odatdagi sozlamalarda server `COMMIT` javobini berishdan oldin transaction'ning commit yozuvigacha bo'lgan WAL'ni barqaror xotiraga yozadi. Jadval sahifasi keyinroq yozilishi mumkin.

**EN** With ordinary durable settings, PostgreSQL flushes WAL through the commit record before acknowledging a local commit. It may modify buffers in memory earlier. The write-ahead rule concerns persistent writes: the WAL describing a dirty page must reach stable storage before that page does. Group commit can share a flush across several transactions.

**UZ** *Checkpoint* tiklashni qayerdan boshlash mumkinligini belgilaydi. Server qayta ishga tushganda kerakli WAL yozuvlarini qayta qo'llaydi. Tugallanmagan transaction o'zgarishlari o'quvchiga tasdiqlangan yozuv sifatida ko'rinmaydi. Agar disk butunlay yo'qolsa, tiklash uchun boshqa joyda saqlangan nusxa va WAL arxivi kerak.

**EN** Recovery starts from the redo position recorded for a checkpoint and replays the required WAL. Uncommitted work stays invisible. A physical standby can consume the same WAL stream. Losing the storage device requires an independent recovery copy. [PostgreSQL WAL introduction](https://www.postgresql.org/docs/current/wal-intro.html)

<a id="scale"></a>

## 9. Scaling reads and writes / Yuklama oshganda

**UZ** Hisobot sekinlashsa, avval sekin so'rovning rejasini, diskdan o'qishni, lock kutish vaqtini va ulanishlar sonini tekshiring. *Connection pool* ochilgan ulanishni keyingi so'rovga qayta beradi. *Replication* o'zgarishlarni asosiy serverdan (*primary*) nusxa serverga (*replica*) uzatadi. Kechikib ishlagan replica bugun qaytgan kitobni hali ham o'quvchida deb ko'rsatishi mumkin. Darhol tasdiq kerak bo'lsa, primary'dan o'qing.

**EN** Measure the slow query, disk reads, lock waits and connection count before changing the architecture. Bound the connection pool so the server can finish work under load. Route delay-tolerant reports to a read replica. For a read immediately after a return, use the primary or wait for the replica to catch up. A mistaken deletion can reach replicas too, so keep recoverable backups.

**UZ** *Cache* ko'p so'raladigan natijani vaqtincha saqlaydi. Uni ma'lumot o'zgarganda yangilash yoki amal qilish muddatini tanlash kerak. *Materialized view* so'rov natijasini bazaning o'zida saqlaydi. Qancha kitob hali qaytmaganini hisoblaymiz, birini qaytarib ko'ramiz va hisobotni yangilaymiz.

**EN** A cache needs an expiry or invalidation rule. A materialized view stores a query result in the database until refreshed. The three reads below give 2, 2 and 1. The rollback restores the loan and the report for the following exercises.

```sql
CREATE MATERIALIZED VIEW open_loan_count AS
SELECT COUNT(*) AS total FROM loans WHERE returned_on IS NULL;

BEGIN;
SELECT total FROM open_loan_count;
UPDATE loans SET returned_on = DATE '2026-02-01' WHERE loan_id = 103;
SELECT total FROM open_loan_count;
REFRESH MATERIALIZED VIEW open_loan_count;
SELECT total FROM open_loan_count;
ROLLBACK;
```

**UZ** *Partitioning* bitta mantiqiy jadvalni bo'laklarga ajratadi. Quyidagi kunlik yozuvlar sanasi bo'yicha joylashadi. Yanvar oralig'ining yuqori chegarasi 1-fevralni qamramaydi. Boshqa sanalar uchun alohida bo'lak bor. So'rov sana bilan chegaralansa, PostgreSQL keraksiz bo'laklarni o'tkazib yuborishi mumkin.

**EN** Partition a large event table by a key that queries actually filter. The January partition includes its lower bound and excludes its upper bound. The default partition receives the February row. Inspect `tableoid` to see the physical destination. Sharding goes further by routing keys across separate database nodes. A stable library branch ID can keep branch-local work together. A popular branch can still overload its shard, and cross-branch totals require combining results.

```sql
CREATE TABLE loan_events (event_day date NOT NULL, book_id integer NOT NULL)
    PARTITION BY RANGE (event_day);
CREATE TABLE loan_events_jan PARTITION OF loan_events
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
CREATE TABLE loan_events_other PARTITION OF loan_events DEFAULT;

INSERT INTO loan_events VALUES (DATE '2026-01-27', 27), (DATE '2026-02-01', 27);
SELECT event_day, tableoid::regclass AS partition_name
FROM loan_events ORDER BY event_day;
```

**UZ** *Sharding* ma'lumotni bir nechta database server'ga taqsimlaydi. Masalan, filial ID'siga qarab so'rovni tegishli serverga yuborasiz. Bitta filial juda band bo'lsa, shu serverga yuk ko'payadi. Barcha filiallar bo'yicha hisobot olish uchun natijalarni yana birlashtirish kerak. [PostgreSQL partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html)

![Replica and shard routing / Replica va shard bo'yicha yo'naltirish](docs/assets/scaling.png)

**UZ** Chizmaning chapida ikkala server bir xil filial ma'lumotini saqlaydi. O'ngida 27-filial A serverida, 28-filial B serverida. Shard'ning o'z replica'si ham bo'lishi mumkin.

**EN** On the left, two servers hold copies of the same branch data. On the right, each shard owns a different branch. Each shard can have its own replicas.

### The Justin Bieber problem / Mashhur postning like hisoblagichi

**UZ** Bir postga birdan ko'p odam kirganini tasavvur qiling. Har safar sahifa ochilganda `likes` jadvalidan aniq sonni hisoblash uchun postga mos yozuvlarni sanash kerak. Index mos yozuvlarni topishga yordam beradi. O'qish ko'payganda oldindan saqlangan `likes_count` arzonroq tushishi mumkin. "Justin Bieber muammosi" shu holatni tushuntirish uchun ishlatiladigan nom. Quyidagi 27-raqamli post o'quv misoli.

**EN** Consider a popular post whose like total is displayed repeatedly. Counting matching likes does work proportional to the entries examined. A stored counter turns the display into a single post lookup. This example models the trade-off sometimes called the Justin Bieber problem. Its schema and traffic assumptions are illustrative.

```sql
CREATE TABLE posts (
    post_id integer PRIMARY KEY,
    likes_count bigint NOT NULL DEFAULT 0 CHECK (likes_count >= 0)
);
CREATE TABLE likes (
    post_id integer REFERENCES posts,
    member_id integer REFERENCES members,
    PRIMARY KEY (post_id, member_id)
);
INSERT INTO posts (post_id) VALUES (27);

PREPARE like_post(integer, integer) AS
WITH added AS (
    INSERT INTO likes (post_id, member_id) VALUES ($1, $2)
    ON CONFLICT (post_id, member_id) DO NOTHING RETURNING post_id
)
UPDATE posts AS p SET likes_count = p.likes_count + 1
FROM added WHERE p.post_id = added.post_id;

EXECUTE like_post(27, 27);
EXECUTE like_post(27, 27);
EXECUTE like_post(27, 28);
SELECT likes_count FROM posts WHERE post_id = 27;
DEALLOCATE like_post;
```

**UZ** 27-raqamli a'zoning ikkinchi so'rovi tarmoqdagi takroriy urinish bo'lishi mumkin. Juft kalit takrorni to'sadi. `RETURNING` faqat yangi yozuv qaytargani uchun counter bir marta oshadi. Uchta so'rovdan keyin ikkita like bor. Like'ni qaytarib olishda ham faqat rostdan o'chgan yozuv hisobdan ayriladi.

**EN** The insert and increment form one atomic statement. Only a successful insert feeds the counter update. The retry adds nothing. Removing a like uses the same rule in reverse. The last query compares the displayed count with the source rows and should return `1 | 1`.

```sql
WITH removed AS (
    DELETE FROM likes WHERE post_id = 27 AND member_id = 28 RETURNING post_id
)
UPDATE posts AS p SET likes_count = p.likes_count - 1
FROM removed WHERE p.post_id = removed.post_id;

SELECT p.likes_count, COUNT(l.member_id) AS actual_count
FROM posts AS p LEFT JOIN likes AS l USING (post_id)
WHERE p.post_id = 27 GROUP BY p.post_id;
```

**UZ** Endi har bir yangi like bitta post qatorini yangilaydi. Shu qator uchun yozuvchilar navbat kutsa, bu *hot row* deyiladi. Lock kutish vaqti o'ssa, counter'ni bir nechta qatorga bo'lib yozish mumkin. Ekrandagi son biroz kechikishi mumkin bo'lsa, o'zgarishlarni guruhlab hisoblash ham mumkin. Ikkala usulda ham `likes` yozuvlari orqali sonni qayta tekshirasiz.

**EN** Faster reads move contention to writes on one hot row. Measure lock waits. If they dominate, split the counter into buckets and sum those smaller counters at read time, or batch updates if the display can lag. Keep an authoritative set of likes for reconciliation.

<a id="storage"></a>

## 10. Storage and workload / Ma'lumot diskda qanday saqlanadi?

**UZ** PostgreSQL'ning odatiy jadvali qatorlarni *heap* deb ataladigan joyda sahifalarga (*pages*) joylaydi. *MVCC* bir yozuvning turli versiyalari orqali har bir transaction'ga tegishli holatni ko'rsatadi. Kitob qaytarilganda yangi row versiyasi yoziladi. Eski versiya hech bir snapshot uchun kerak bo'lmay qolgach, `VACUUM` uning joyini qayta ishlatishga tayyorlaydi.

**EN** PostgreSQL heap tables store row versions on pages. With multiversion concurrency control (MVCC), a reader can still see an earlier committed version while another session updates the row. Vacuum reclaims reusable space after old versions are no longer visible. Analyze refreshes the statistics used to plan later queries. [PostgreSQL MVCC](https://www.postgresql.org/docs/current/mvcc-intro.html)

```sql
SELECT pg_relation_size('loans') AS heap_bytes,
       pg_indexes_size('loans') AS index_bytes;
```

**UZ** Natija baytlarda chiqadi. Hajm PostgreSQL sozlamalari va jadval tarixi bilan o'zgaradi. *Row store* bitta loan'ning bir nechta ustunini birga olishga qulay. *Column store* ma'lumotni ustunma-ustun saqlaydi. Masalan, yillik hisobotga faqat sana va miqdor kerak bo'lsa, shu ustunlarni o'qish kifoya.

**EN** The byte counts depend on allocation and table history. For a checkout desk, a row store suits small reads and updates of complete records (OLTP). For a yearly analysis across millions of loans, a column store can read and compress just the few columns being aggregated (OLAP). Measure with your actual read and write mix.

<a id="data"></a>

## 11. Fake datasets and psql / Mashq ma'lumoti va psql

**UZ** *Synthetic dataset* - mashq uchun yaratilgan sun'iy yozuvlar. Kutubxona misoliga qo'shimcha 27 ta a'zo tayyorlash uchun ikkita usul bor. Saytdan CSV oling yoki PostgreSQL ichida bir xil natijani qayta yarating.

**EN** Generate 27 fictional members. A CSV lets you practice importing a file. A deterministic SQL generator gives every reader the same IDs and expected counts.

| Generator | How to use it / Qanday ishlatiladi |
|---|---|
| [Mockaroo](https://www.mockaroo.com/) | Set the row count to 27. Keep two ordered fields, `member_id` (Row Number) and `name` (First Name). Export CSV with a header. / 27 qator tanlang. Avval qator raqami, keyin ism maydonini qo'ying. CSV'ni sarlavhasi bilan oling. |
| [generatedata.com](https://generatedata.com/) | Build a two-column dataset with an incrementing ID and a name, then export 27 rows as CSV. / Ikki ustun qo'shing: ketma-ket ID va ism. 27 qatorni CSV qilib oling. |

```sql
CREATE TEMP TABLE sample_members (member_id integer PRIMARY KEY, name text NOT NULL);
INSERT INTO sample_members
SELECT n, 'Reader ' || n FROM generate_series(1, 27) AS ids(n);
SELECT COUNT(*) AS rows, MAX(member_id) AS last_id FROM sample_members;
```

**UZ** Natija `27 | 27`. CSV yo'lini ham sinash uchun faylni `members_27.csv` nomi bilan `psql` ishga tushgan papkaga saqlang. Quyidagi buyruqlarni `psql` ichida bajaring. Ular CSV'ni boshqa vaqtinchalik jadvalga oladi. Header tashlab ketiladi, qiymatlar ustunlar tartibida olinadi.

**EN** Optional import lab: save the two-column file as `members_27.csv` in the directory where you launched `psql`. Run the following in that session. The client reads the local file and skips its header. Expect 27 imported rows when the file has 27 data records.

```psql
CREATE TEMP TABLE imported_members (member_id integer PRIMARY KEY, name text NOT NULL);
\copy imported_members (member_id, name) FROM 'members_27.csv' WITH (FORMAT csv, HEADER true)
SELECT COUNT(*) AS imported_rows FROM imported_members;
```

| psql command | Purpose / Vazifa |
|---|---|
| `\conninfo`, `\l`, `\c library_27` | Show connection, list databases, switch database / Ulanishni ko'rish, bazalarni sanash, boshqa bazaga o'tish |
| `\dt`, `\d books`, `\d+ loans` | List tables and inspect columns, keys and indexes / Jadvallar, ustunlar, kalitlar va index'larni ko'rish |
| `\dn`, `\du` | List schemas and roles / Schema va role'larni ko'rish |
| `\timing on`, `\q` | Show elapsed time, exit the client / Vaqtni o'lchash, client'dan chiqish |

<a id="practice"></a>

## 12. Practice / Mustaqil mashqlar

### Library design / Kutubxona tuzilishi

**UZ** Quyidagi 15 vazifa uchun boshqa bo'sh mashq bazasida ishlang. `books` bu safar muallifga bog'langan asarni bildiradi. Vazifalarni tartib bilan bajaring. 12-vazifa oldidan o'chirish qaysi qatorlarga ta'sir qilishini aytib ko'ring.

**EN** Use a separate empty practice database for these 15 design tasks. Here a book represents a work with an author. Work down the table. Before task 12, predict which dependent rows would be deleted.

| | Task | Vazifa |
|---|---|---|
| 1 | Create authors with an integer primary key, required name and optional country. | Muallifga ID, majburiy ism va ixtiyoriy mamlakat ajrating. |
| 2 | Add three authors from different countries with IDs 27, 28 and 29. | Uch mamlakatdan bittadan muallif kiriting. ID'lari 27, 28 va 29 bo'lsin. |
| 3 | Create books with an ID, required title and optional publication year. | Kitobga ID, majburiy nom va ixtiyoriy nashr yili ajrating. |
| 4 | Add five books, including one with an unknown year and one from 1890. | Beshta kitob kiriting. Birining yili noma'lum, bittasi 1890-yilda chiqqan bo'lsin. |
| 5 | Set missing years to 2020. Check the affected rows with RETURNING. | Yili bo'sh qolgan kitoblarga 2020 yozing. O'zgarishni RETURNING bilan ko'ring. |
| 6 | Add an author ID to books and name the foreign key. | Kitobga muallif ID'sini qo'shing va foreign key'ga nom bering. |
| 7 | Enforce unique author names for this exercise. Consider authors who share a name in a real catalog. | Mashq uchun muallif ismini UNIQUE qiling. Haqiqiy katalogda ismdoshlarni qanday saqlaysiz? |
| 8 | Assign two books to author 27 with one update. | Ikki kitobni bitta UPDATE orqali 27-raqamli muallifga bog'lang. |
| 9 | Delete books published before 1900 and inspect the returned titles. | 1900-yildan oldingi kitoblarni o'chiring. Qaysi nomlar o'chganini chiqaring. |
| 10 | Create members and insert three names and joining dates at once. | A'zolar jadvalini yarating. Uchta ism va a'zolik sanasini birdan kiriting. |
| 11 | Link books and categories with a junction table. Prevent duplicate pairs. | Kitob va toifani oraliq jadvalda bog'lang. Bir juftlik ikki marta yozilishini to'sing. |
| 12 | Replace the author foreign key with ON DELETE CASCADE. Test deleting an author in a transaction and roll it back. | Muallif uchun ON DELETE CASCADE o'rnating. O'chirishni transaction ichida sinab, bekor qiling. |
| 13 | Add a named CHECK for years from 1000 to 2026 in this fixed catalog snapshot. | Shu katalog nusxasida yilni 1000 va 2026 oralig'ida saqlaydigan CHECK qo'shing. |
| 14 | Move author 27's books to 28, then remove 27 in the same transaction. | 27-raqamli muallif kitoblarini 28-ga o'tkazing va eski muallifni shu transaction ichida o'chiring. |
| 15 | Repeat the identity exercise in section 5. Predict the first ID after each truncate. | 5-bo'limdagi identity mashqini takrorlang. Har bir TRUNCATE'dan keyingi ID'ni ayting. |

### Payroll analysis / Maoshlarni tahlil qilish

**UZ** Quyidagi ma'lumotni asosiy mashq bazasi `library_27` ga kiriting. Har bir qator bitta xodim. Masalan, 27-raqamli xodim Shoxruh savdo bo'limida ishlaydi. Quyida shu jadval uchun 15 ta savol bor.

**EN** Return to the main practice session for the payroll dataset from the original notes. Each row records one employee, department, salary, hire date and city. Employee 27 is Shoxruh in Sales. Use these fixed rows to compare your answers.

```sql
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(50),
    salary NUMERIC,
    hire_date DATE,
    city VARCHAR(50)
);

INSERT INTO employees (name, department, salary, hire_date, city) VALUES
('Ali', 'IT', 5000, '2020-01-15', 'Toshkent'),
('Vali', 'Sales', 3500, '2021-03-10', 'Samarqand'),
('Guli', 'IT', 6000, '2019-05-20', 'Toshkent'),
('Olim', 'HR', 4000, '2022-01-01', 'Buxoro'),
('Zuhra', 'Sales', 4200, '2020-11-12', 'Toshkent'),
('Anvar', 'IT', 5500, '2023-02-01', 'Samarqand'),
('Dilshod', 'Marketing', 4800, '2021-07-15', 'Toshkent'),
('Sevara', 'Finance', 5200, '2019-11-30', 'Namangan'),
('Javohir', 'IT', 6200, '2018-08-22', 'Toshkent'),
('Maftuna', 'HR', 3800, '2022-03-18', 'Samarqand'),
('Rashid', 'Sales', 4100, '2020-06-25', 'Andijon'),
('Nodira', 'IT', 5800, '2021-09-10', 'Toshkent'),
('Bekzod', 'Marketing', 4500, '2023-01-05', 'Buxoro'),
('Shahnoza', 'Finance', 5300, '2020-04-12', 'Toshkent'),
('Jasur', 'IT', 5100, '2022-07-30', 'Samarqand'),
('Fotima', 'Sales', 3600, '2021-12-05', 'Qarshi'),
('Sanjar', 'IT', 6500, '2017-10-20', 'Toshkent'),
('Malika', 'HR', 4200, '2023-03-15', 'Toshkent'),
('Islom', 'Marketing', 4700, '2020-09-08', 'Samarqand'),
('Kamola', 'Finance', 5400, '2019-12-25', 'Andijon'),
('Sherzod', 'IT', 5900, '2021-05-14', 'Toshkent'),
('Dilobar', 'Sales', 3900, '2022-08-20', 'Buxoro'),
('Farruh', 'IT', 6300, '2018-03-30', 'Namangan'),
('Gulnora', 'Marketing', 4400, '2023-04-22', 'Toshkent'),
('Aziz', 'Finance', 5600, '2019-07-17', 'Samarqand'),
('Madina', 'IT', 5400, '2020-10-11', 'Toshkent'),
('Shoxruh', 'Sales', 3700, '2021-11-19', 'Qarshi'),
('Zarina', 'HR', 4100, '2022-05-28', 'Toshkent'),
('Rustam', 'Marketing', 4900, '2020-02-14', 'Andijon'),
('Nigora', 'Finance', 5700, '2018-12-01', 'Buxoro');
```

| | Question | Savol |
|---|---|---|
| 1 | List names and salaries. | Ism va maoshlarni chiqaring. |
| 2 | Who earns more than 4500? | Kimning maoshi 4500 dan yuqori? |
| 3 | Sort by hire date, newest first, then by ID for ties. | Eng yangi xodimdan boshlang. Sana teng bo'lsa, ID bo'yicha tartiblang. |
| 4 | List distinct departments. | Har bir bo'lim nomini bir marta chiqaring. |
| 5 | Find the three highest-paid employees. | Maoshi eng yuqori uch xodimni toping. |
| 6 | Which names start with A? | Kimning ismi A bilan boshlanadi? |
| 7 | What is the total monthly payroll? | Bir oylik jami maosh qancha? |
| 8 | Count employees in each department. | Har bir bo'limda nechta xodim bor? |
| 9 | Who joined from 2020 through 2022 inclusive? | 2020-yil boshidan 2022-yil oxirigacha kim ishga kirgan? |
| 10 | Find employees in Toshkent or Samarqand. | Toshkent yoki Samarqanddagi xodimlarni toping. |
| 11 | Which departments average more than 4000? | Qaysi bo'limda o'rtacha maosh 4000 dan yuqori? |
| 12 | Use a subquery to find everyone tied for the maximum salary. | Eng yuqori maoshni subquery bilan toping. Shu maoshni oladiganlarning hammasini chiqaring. |
| 13 | Keep cities whose minimum salary exceeds 3000. | Eng kam maoshi ham 3000 dan yuqori bo'lgan shaharlarni qoldiring. |
| 14 | Return department totals and a grand total with ROLLUP. | ROLLUP bilan bo'limlar jami va umumiy summani chiqaring. |
| 15 | Use CASE to label salaries above 5000 as High, 3500 through 5000 as Medium, the rest as Low. | CASE bilan maoshga belgi bering: 5000 dan yuqori High, 3500-5000 Medium, qolganlari Low. |

<details>
<summary>Check your answers / Javoblarni tekshirish</summary>

```sql
SELECT id, name, department FROM employees WHERE id = 27;

SELECT name, department, salary FROM employees
WHERE salary = (SELECT MAX(salary) FROM employees);

SELECT department, COUNT(*) AS staff, SUM(salary) AS payroll
FROM employees GROUP BY ROLLUP (department)
ORDER BY department NULLS LAST;
```

**UZ** Eng katta maosh Sanjarniki - 6500. `ROLLUP` bergan oxirgi qatorda 30 xodim va jami 147300 chiqadi. Bu qatorni bo'limlar qatorlari bilan yana qo'shsangiz, xodimlar ikki marta sanaladi.

**EN** Sanjar in IT earns 6500. The final rollup row counts all 30 employees and totals 147300. Adding it back into the departmental rows would count everyone twice.

</details>

**UZ** Keyingi mashq uchun bir hafta davomida qaysi kitoblar hali qaytmaganini ko'rsatadigan hisobot tuzing. Sana chegaralarini belgilang, qaytarilgan kitob bilan sinang, keyin rejasini o'qing.

**EN** For a follow-up project, report which books were still on loan at the end of a chosen week. Define the cutoff, include a returned book as a test case, then examine the plan. [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html)
