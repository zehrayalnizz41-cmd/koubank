# KOÜBANK V0.3 — FastAPI Web Service (sunum demosu)
Bu güncelleme, V0.2 GitHub deposunun köküne eklenir: main.py, requirements.txt, .gitignore, index.html, test_web.py ve bu kılavuz. academy.js, content.js, app.js ve test.js dosyaları yerinde kalır. Proje klasöründeki .git dizinine dokunmayın.

## Render kurulumu
- New > Web Service > Git Provider > zehrayalnizz41-cmd/koubank (private)
- Language: Python 3; Branch: main; Root Directory: boş
- Build Command: pip install -r requirements.txt
- Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
- Health Check Path: /healthz
- Instance Type: mevcut ücretsiz veya ücretli seçeneklerden ihtiyacınıza uygun olanı seçin. Ücretsiz plan varsa boşta bekleme sonrası ilk açılış gecikebilir.
- Environment Variables: KOUBANK_DEMO_USERNAME = demo (isteğe göre değiştirin)
- Environment Variables: KOUBANK_DEMO_PASSWORD = sadece sizin bildiğiniz, en az 16 karakterli güçlü ASCII parola. Parolayı GitHub'a, sohbet mesajına veya kaynak dosyalarına yazmayın. Render üzerinden ayarlayın. Varsayılan parola yok; ayarlanmazsa sağlık kontrolü 503 verir ve site açılmaz.
- Deploy Web Service. Render'ın HTTPS adresinde ziyaretçi, tarayıcının kullanıcı adı/parola penceresini görür.

## Yerel doğrulama
Git Bash:
python -m pip install -r requirements.txt
export KOUBANK_DEMO_USERNAME=demo
read -rs -p "Demo password (16+ ASCII): " KOUBANK_DEMO_PASSWORD; echo
export KOUBANK_DEMO_PASSWORD
python -m uvicorn main:app --host 127.0.0.1 --port 8000
Tarayıcı: http://127.0.0.1:8000
Test: python -m pip install httpx && python -m unittest test_web.py
Mevcut JS testi: node test.js

## Kapsam ve güvenlik
Bu sürüm FastAPI ile sunum erişimini sunucuda doğrular; HTTPS üzerinden ortak demo kullanıcı adı ve parola kullanır. Sadece dört uygulama dosyası yetkili ziyaretçiye sunulur. Parola sunucu ortamında tutulur. Tarayıcı parola bilgisini oturumda hatırlayabilir, uygulamada gerçek çıkış mekanizması yoktur; gösterim için özel pencere kullanın.
33 modül, 195 soru, banka işlevleri ve mevcut yerel demo paneli korunur. Başarı ve işlem kayıtları cihazın tarayıcı depolamasında kalır. Gerçek öğrenci/akademisyen yetkilendirmesi, merkezi veritabanı, sunucu tarafında not doğrulama ve denetim, parola deneme sınırlandırması, kurumsal oturum yönetimi bulunmaz. Giriş bilgisi ortak demo içindir; gerçek verileri girmeyiniz. Yetkili ziyaretçi JS dosyalarını inceleyebilir. Öğrenci ve akademisyen ayrımı şu anda yalnızca arayüz demosudur.
Üniversite ölçeğinde kullanımdan önce kişisel kullanıcılar, rol tabanlı backend, güvenli merkezi veri tabanı, kayıtlar ve sınav doğrulaması ayrı geliştirilmelidir.

Resmi kaynaklar:
https://render.com/docs/deploy-fastapi
https://render.com/docs/configure-environment-variables
https://fastapi.tiangolo.com/advanced/security/http-basic-auth/
