def ozellik_cikar(url):
    return {
        "uzunluk": len(url),
        "nokta_sayisi": url.count("."),
        "at_var_mi": int("@" in url),

    }

print(ozellik_cikar("http://giris.banka.example.com/a@b"))