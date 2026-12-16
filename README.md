# KOÜBANK V0.2 — Bankacılık Oryantasyon ve Mesleki Eğitim Simülasyonu
Geliştirme: Dr. Zehra Yalnız. Kurgusal eğitim prototipi; gerçek banka ve KOÜ'nün resmî sistemi değildir.

## Kurulum
- ZIP dosyasını tamamen ayıklayın. KOUBANK_V0_2 klasöründeki index.html dosyasını Edge veya Chrome ile açın.
- Alternatif: Bağımsız KOUBANK_V0_2.html tek dosyası internet olmadan çalışır.
- V0.1 ile farklı localStorage anahtarı kullanılır. V0.1 ilerlemesi taşınmaz ve silinmez.
- Tarayıcı profili ve dosya yolu değiştiğinde yerel kayıtlar farklı olabilir. Gizli tarayıcı modunda kayıtlar kalıcı olmayabilir.

## İçerik
- 33 modül: 7 oryantasyon, 8 hizmet içi eğitim, 15 işlem uygulaması, 3 vaka.
- 150 konu değerlendirme sorusu + 45 işlem bilgisi sorusu; toplam 195 soru.
- İlk 15 modülde hedef, genişletilmiş konu içeriği, örnek, açıklamalı test ve uygulama kaydı.
- 50 kurgusal müşteri, 50 başlangıç TRY hesap, USD hesap açılışı, sentetik tutarlar.
- 15 işlem görevi: müşteri, hesap, kasa, havale, mevduat, kart blokesi, iki kredi analizi, döviz, fon, çek, POS, sigorta teklifi, onay, muhasebe.
- İşlem kavramları ve tipleri öğretilir; her ürün için tam gerçek bankacılık motoru yoktur. İşlem görevleri sabit örnek senaryolardır. Onaylanan doğru görev tekrar bakiye değiştirmez.
- Mesaj kutusu: üç ayrı görevlendirme planı, doğrudan modül açma, okundu, yanıtlama, yeni mesaj, tamamlanma raporu, gönderilenler, bildirim kayıtları. Mesajlar yerel simülasyon kayıtlarıdır; dışarı gönderilmez.
- Yönetici demo paneli: çoklu yerel profil, sınıf, görev atama, başarı eşiği, eğitim yetki limiti (0 < limit < 785.000 TL), karar kuyruğu. Yönetici onayı simülasyon bakiyelerini değiştirir.
- Öğrenci raporu: puanlar, süre, tamamlanma, ek bilgi kontrolü, CSV (Excel'de açılabilir), tarayıcı yazdırma/PDF.
- Örnek mentor Murat Aydın; önceden yazılmış profesyonel konuşma. Üç vaka, her biri beş aşama. Yapay zekâ ve sesli avatar yok.
- Açık uçlu bildirim ve analiz metinleri kayıt olarak tutulur; içerikleri otomatik semantik puanlanmaz.
- Uygulamalı kayıtlar ve test puanları bir eğitim göstergesidir; bilimsel doğrulama yapılmamıştır.

## Güvenlik ve kapsam
- Yalnızca yerel demo; kimlik doğrulama, sunucu, veritabanı, çok cihazlı kullanım ve güvenli sınav denetimi henüz yok. Öğretmen görünümüne ana menüden geçilebilir. Gerçek kişisel veri girmeyin; eğitim kodları ve kurgusal adlar kullanın.
- Tüm hesap numaraları, müşteriler, bakiye, oran ve yetkiler sentetiktir. Gerçek IBAN, kart verisi, ödeme ağı kullanılmaz. Faiz ve stopaj örnekleri varsayımsaldır.
- Üniversite/kurum kullanımı öncesinde alan uzmanları, yürürlükteki düzenlemeler, bilgi güvenliği ve erişilebilirlik açısından inceleme gerekir.
- Resmî kaynaklar konu anlatımında bağlantı olarak verilmiştir. Bu bir yetkili bankacılık/İSG sertifikasyon eğitimi değildir.

## Test
Node.js mevcutsa klasörde: node test.js
Test; 33 modülün üretimini, 195 soruyu, bütün 15 işlemi, bakiye ve kart durumunu, tekrarlı onay/işlem önlemini, 3 vakayı, 3 mesaj görev akışını, öğrenci profil izolasyonunu ve temel rapor ekranlarını kontrol eder. Gerçek tarayıcıda görsel test bu ortamda Chromium çalıştırılabilir dosyası olmadığı için gerçekleştirilememiştir. Windows'ta ilk açılışta görsel ve tıklama kontrolü önerilir.
