# 🏦 Banka Yönetim Sistemi (Python CLI)

Bu proje, Python ile geliştirilmiş basit bir **banka hesap yönetim sistemidir**. Kullanıcı hesap oluşturabilir, para yatırabilir, para çekebilir ve bakiye sorgulayabilir.

---

## 🚀 Özellikler

- Hesap oluşturma  
- Para yatırma  
- Para çekme  
- Bakiye sorgulama  
- Basit hata kontrolü  
- CLI (komut satırı) menü sistemi  

---

## 🧠 Nasıl Çalışır?

Sistem bir `dictionary (hesaplar)` yapısı kullanır:

- Anahtar: kullanıcı adı  
- Değer: bakiye  

Örnek:
```python
hesaplar = {
    "ahmet": 1500,
    "ayse": 3000
}