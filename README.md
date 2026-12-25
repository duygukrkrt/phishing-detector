# Phishing URL Tespit Aracı

Şüpheli URL'leri makine öğrenmesiyle tespit etmeyi amaçlayan öğrenme projem. Şu an adresten özellik çıkaran bölüm hazır. Bu özelliklerle karar verecek model henüz yok.

## Özellikler

`ozellik_cikar(url)` bir adresten şunları çıkarır:

| Özellik | Anlamı |
|---|---|
| `uzunluk` | Adresin karakter sayısı |
| `nokta_sayisi` | Nokta sayısı |
| `at_var_mi` | `@` işareti varsa 1, yoksa 0 |
| `tire_sayisi` | Tire sayısı |
| `ip_mi` | Site adı yerine IP adresi yazılmışsa 1, yoksa 0 |
| `supheli_kelime` | "login", "verify", "secure", "account", "update" ve "bank" kelimelerinden kaçının geçtiği |

## Kurulum

Python 3 yeterli, ek paket gerekmez.

```bash
git clone https://github.com/duygukrkrt/phishing-detector.git
cd phishing-detector
```

## Kullanım

Örnek adresleri denemek için:

```bash
python features.py
```

Kendi kodunda kullanmak için:

```python
from features import ozellik_cikar

ozellik_cikar("http://secure-login.example.com/verify")
# {'uzunluk': 38, 'nokta_sayisi': 2, 'at_var_mi': 0, 'tire_sayisi': 1, 'ip_mi': 0, 'supheli_kelime': 3}
```

## Teknolojiler

Python standart kütüphanesi (`ipaddress`, `urllib.parse`)

## Günlük ilerleme

- **1. gün:** Sanal ortam kurdum; uzunluk, nokta sayısı ve @ özelliklerini yazdım.
- **2. gün:** Tire sayısı, IP adresi kontrolü ve şüpheli kelime sayısı özelliklerini ekledim.

## Lisans

MIT, ayrıntı için [LICENSE](LICENSE).
