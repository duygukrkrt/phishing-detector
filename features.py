import ipaddress #bir yazının ip adresi olup olmadığını kontrol eder 
from urllib.parse import urlsplit #url yi parçalar
SUPHELI_KELIMELER = ["login", "verify", "secure", "account", "update", "bank"] # adrete geçme ihtiamli olan kelimeler

def ip_mi(url): # url yi alır ve ip adresi olup olmadığını kontrol eder
    if "://" not in url: # http:// yazılmamışsa site kısmı bulunamaz, başına // eklenir
        url = "//" + url
    try: # denemme 
        host = urlsplit(url).hostname # url yi parçalar ve site kısmını alır
        ipaddress.ip_address(host) # ip adrs değilse hata verir
        return 1 # hata çımadıysa ip dir
    except ValueError: # hata cıkarsa ip adresi değildir
        return 0 # ip değildir

def supheli_kelime_sayisi(url): # şupheli kelime sayisi
    url = url.lower() # url yi kucuk harf yapar
    sayac = 0 
    for kelime in SUPHELI_KELIMELER: #keliemleri gezer
        if kelime in url:
            sayac += 1
    return sayac
    
def ozellik_cikar(url): # url yi alır ve özelliklerini çıkarır
    return {
        "uzunluk": len(url),
        "nokta_sayisi": url.count("."),
        "at_var_mi": int("@" in url),
        "tire_sayisi": url.count("-"),
        "ip_mi": ip_mi(url),
        "supheli_kelime": supheli_kelime_sayisi(url),
    }

if __name__ == "__main__": # sadece dosya doğrudan çalıştırılınca örnekleri yazdırır
    print(ozellik_cikar("http://banka-giris-guvenli.example.com"))
    print(ozellik_cikar("http://giris.banka.example.com/a@b"))
    print(ozellik_cikar("http://192.168.1.5/login"))
    print(ozellik_cikar("http://secure-login.example.com/verify"))
