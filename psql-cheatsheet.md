# PostgreSQL (psql) Cheatsheet: Qo'llanma

Ushbu qo'llanma PostgreSQL terminal interfeysi (`psql`) va SQL so'rovlarini samarali boshqarish uchun eng muhim buyruqlarni o'z ichiga oladi.

## Asosiy psql Buyruqlari

### Ulanish va Tizim ma'lumotlari

| Buyruq | Vazifasi |
| --- | --- |
| `psql -U user -d db` | Terminaldan ma'lum bazaga ulanish |
| `\c db_name` | Boshqa bazaga o'tish (Connect) |
| `\l` | Barcha ma'lumotlar bazalari ro'yxati |
| `\conninfo` | Joriy ulanish haqida ma'lumot |
| `\q` | Chiqish (Quit) |

### Strukturani ko'rish (Meta-buyruqlar)

| Buyruq | Vazifasi |
| --- | --- |
| `\dt` | Jadvallar ro'yxati |
| `\d table_name` | Jadval strukturasi (ustunlar, tiplar, kalitlar) |
| `\d+ table_name` | Jadval haqida batafsil ma'lumot (commentlar, hajm) |
| `\du` | Foydalanuvchilar va ularning huquqlari |
| `\dn` | Schema'lar ro'yxati |

---

## Ma'lumotlar bilan Ishlash (DML)

### CRUD Operatsiyalari

```sql
-- Qo'shish
INSERT INTO users (username, email) VALUES ('behruz', 'b@example.com');

-- O'qish (Limit va Offset bilan sahifalash)
SELECT * FROM users ORDER BY id DESC LIMIT 10 OFFSET 20;

-- Yangilash
UPDATE users SET email = 'new@mail.com' WHERE id = 5;

-- O'chirish
DELETE FROM users WHERE id = 5;

```

**O'rganishda davom etamiz**

---

Ushbu konspekt bilan PostgreSQL bo'yicha nazariy va amaliy qism deyarli yakuniga yetdi. Navbatdagi qadamda Express.js bilan bazani qanday ulashni ko'rib chiqamizmi?
