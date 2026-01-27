# Ma'lumot Turlari

Har bir ustun faqat ma'lum turdagi ma'lumotni saqlaydi. To'g'ri ma'lumot turini tanlash - bu nafaqat texnik, balki arxitektorlik qarori. Uning ahamiyati:

1. **Aniqlik**: Noto'g'ri tip noto'g'ri natija beradi (matnni raqam sifatida solishtirish).
2. **Tezlik**: PostgreSQL turiga qarab ma'lumotni optimallashtiradi.
3. **Xotira samaradorligi**: Kerakli joyda kichik tip ishlatish bazani yengillashtiradi.
4. **Moslik**: Turli dasturlar bilan integratsiyada xatolarni kamaytiradi.

## Matn Turlari

| Type | Tavsif | Mening Misolim | Qo'llanilishi |
|------|--------|----------------|---------------|
| `CHAR(n)` | Belgilangan uzunlikdagi matn. To'liq bo'lmasa bo'shliq qoldiradi. | `CHAR(10)` uchun 'Abdukarim' -> 'Abdukarim_' (bo'shliq qo'shilgan) | ID Card kodlari, daraja belgilari, telefon kodlari |
| `VARCHAR(n)` | O'zgaruvchan uzunlikdagi matn. Matn uzunligiga moslashadi. | `VARCHAR(10)` uchun 'Abdukarim' -> 'Abdukarim' (o'zgaruvchan) | Foydalanuvchi ismlari, email manzillar, URL lar |
| `TEXT` | Cheklanmagan uzunlikdagi matn. PostgreSQL'da cheksiz. | Butun kitob matnini saqlash mumkin | Blog postlar, izohlar, mahsulot tavsiflari |

**Farqlar**: CHAR - belgilangan uzunlik, VARCHAR - maksimal uzunlik, TEXT - cheksiz uzunlik.

## Raqamli Turlari

| Type | Tavsif | Mening Misolim | Qo'llanilishi |
|------|--------|----------------|---------------|
| `INTEGER/INT` | Oddiy butun sonlar (-2.1M dan +2.1M gacha) | Yosh: 25, Miqdor: 150, ID: 12345 | Identifikatorlar, miqdorlar |
| `BIGINT` | Juda katta butun sonlar (-9.2Q dan +9.2Q gacha) | Bank hisob raqami: 123456789012345 | Yirik raqamlar, global identifikatorlar |
| `SMALLINT` | Kichik butun sonlar (-32K dan +32K gacha) | Oylik kun: 15, Reyting: 4, Soat: 14 | Cheklangan oraligdagi qiymatlar |
| `NUMERIC(p,s)` | Aniq o'nlik sonlar (p-umumiy, s-kasr) | Narx: 12345.67 (NUMERIC(7,2)), Vazn: 75.500 | Moliyaviy hisob-kitoblar, o'lchovlar |
| `REAL/DOUBLE` | Taxminiy o'nlik sonlar | Harorat: 36.6, Pi: 3.1415926535 | Ilmiy hisob-kitoblar, statistikalar |

**Farqlar**: INTEGER - oddiy butun, BIGINT - katta butun, NUMERIC - aniq o'nlik, REAL - taxminiy o'nlik.

## Sana/Vaqt Turlari

| Type | Tavsif | Mening Misolim | Qo'llanilishi |
|------|--------|----------------|---------------|
| `DATE` | Faqat sana (yil-oy-kun) | 2025-11-01, 1990-05-15 | Tug'ilgan kunlar, buyurtma sanalari |
| `TIME` | Faqat vaqt (soat:daq:son) | 14:30:00, 09:15:45 | Ish vaqtlari, dars jadvallari |
| `TIMESTAMP` | Sana + vaqt (vaqt zonasiz) | 2025-11-01 14:30:00 | Tizim vaqtlari, ro'yxatga olish vaqti |
| `TIMESTAMPTZ` | Sana + vaqt + vaqt zonasi | 2025-11-01 14:30:00+05:00 | Xalqaro tizimlar, server vaqti |
| `INTERVAL` | Vaqt oralig'i | '3 days', '2 hours 30 minutes' | Muddatlar, vaqt farqlari |

**Farqlar**: DATE - faqat sana, TIME - faqat vaqt, TIMESTAMP - sana+vaqt, TIMESTAMPTZ - sana+vaqt+zona.

## Boshqa Turlar

| Type | Tavsif | Mening Misolim | Qo'llanilishi |
|------|--------|----------------|---------------|
| `BOOLEAN` | Mantiqiy qiymat (TRUE/FALSE) | Haqiqiy: TRUE, Yolg'on: FALSE | Holatlar, bayroqlar, faollik |
| `UUID` | Yagona identifikator | 123e4567-e89b-12d3-a456-426614174000 | Foydalanuvchi ID, sessiya identifikatorlari |
| `JSON/JSONB` | JSON formatidagi ma'lumot | {"nomi": "Ali", "yosh": 25} | API ma'lumotlari, konfiguratsiyalar |
| `ARRAY` | Massiv qiymatlari | {1,2,3}, {'qizil','yashil','ko'k'} | Ko'p qiymatli maydonlar, belgilar |
| `BYTEA` | Ikkilik (binary) ma'lumot | Rasm, fayl, shifrlangan matn | Fayllar, rasmlar, shifrlar |
| `ENUM` | Cheklangan qiymatlar to'plami | 'erkak', 'ayol', 'boshqa' | Jins, holatlar, darajalar |

**Farqlar**: BOOLEAN - oddiy ha/yo'q, UUID - yagona ID, JSON - struktur ma'lumot, BYTEA - ikkilik ma'lumot.

## Tanlash Qoidalari

1. **Matn uchun**:
   - Belgilangan uzunlik: `CHAR` (masalan, telefon kodi: '998')
   - O'zgaruvchan uzunlik: `VARCHAR` (masalan, ism: 'Ali')
   - Uzun matn: `TEXT` (masalan, tavsif)

2. **Raqam uchun**:
   - Butun son: `INTEGER` yoki `SMALLINT`
   - Katta butun: `BIGINT`
   - Aniq o'nlik: `NUMERIC` (moliyaviy)
   - Taxminiy: `REAL` (ilmiy)

3. **Vaqt uchun**:
   - Faqat sana: `DATE`
   - Faqat vaqt: `TIME`
   - Vaqt zonasini hisobga oladigan: `TIMESTAMPTZ`
   - Oraliq: `INTERVAL`

4. **Maxsus holatlar**:
   - Ha/yo'q: `BOOLEAN`
   - Yagona ID: `UUID`
   - Struktur ma'lumot: `JSON`
   - Fayl: `BYTEA`

## Muhim Maslahatlar

1. **NUMERIC ishlating, FLOAT emas** moliyaviy hisob-kitoblarda
2. **TIMESTAMPTZ ishlating**, oddiy TIMESTAMP emas xalqaro tizimlarda
3. **VARCHAR(255)** standart o'lcham sifatida, lekin haqiqiy ehtiyojga qarab
4. **TEXT** uzun matnlar uchun eng yaxshi tanlov
5. **SMALLINT** kichik raqamlar uchun xotirani tejash

**Dokumentatsiya**: Batafsil ma'lumot uchun [PostgreSQL rasmiy dokumentatsiyasi](https://www.postgresql.org/docs/14/datatype.html)

Keyingi mavzu: Cheklovlar (Constraints)
