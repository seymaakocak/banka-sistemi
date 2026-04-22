hesaplar = {}
def menu():
    print("banka sistemine hoş geldiniz")
    print("yapacağınız işlemi seçiniz")
    print("1-hesap oluşturma")
    print("2-para yatırma")
    print("3-para çekme")
    print("4-bakiye sorgulama")
    print("5-çıkış")

def hesap_olustur():
    isim = input("Hesap sahibi adı: ").lower()

    if isim in hesaplar:
        print("Bu kullanıcı zaten var!")
    else:
        hesaplar[isim] = 0
        print("Hesap oluşturuldu!")



def para_yatırma():
    isim = input("Hesap sahibi adı: ").lower()
    
    if isim in hesaplar:
        print("Başarıyla giriş yaptınız")
        para =int( input("yatırmak istediğiniz miktarı yazınız"))
        hesaplar[isim] += para
        print(f"{para}TL başarıyla yatırıldı")
        print(f"{hesaplar[isim]}TL güncel bakiyeniz " )
    else:
        print("Lütfen hesap oluşturunuz")


def para_cekme(): 
    isim = input("Hesap sahibi adı: ").lower()

    if isim in hesaplar:
        try:
            tutar = int(input("Para çekmek istediğiniz tutarı yazınız: "))
            
            if hesaplar[isim] >= tutar:
                hesaplar[isim] -= tutar
                print(f"Hesabınızdan {tutar} TL para çekildi.")
                print(f"Güncel bakiyeniz: {hesaplar[isim]} TL.")
            else:
                print("İşlem geçersiz, bakiyeniz yetersiz.")
        
        except ValueError: # Sayı yerine harf girilirse ValueError verir
            print("Lütfen sadece sayısal bir tutar giriniz.")
    else:
        print("Lütfen hesap oluşturunuz.")



def bakiye_sorgula():
    isim = input("Hesap sahibi adı: ").lower()
    
    if isim in hesaplar:
        print("Başarıyla giriş yaptınız")
        print(f"{hesaplar[isim]}TL güncel bakiyeniz " )
       
    else:
        print("Lütfen hesap oluşturunuz")



while True:
    menu()
    secim = input("Seçiminiz: ")

    if secim == "1":
        hesap_olustur()

    elif secim == "2":
        para_yatırma()

    elif secim == "3":
        para_cekme()

    elif secim == "4":
        bakiye_sorgula()

    elif secim == "5":
        print("Çıkış yapılıyor...")
        break

    else:
        print(" Geçersiz seçim")