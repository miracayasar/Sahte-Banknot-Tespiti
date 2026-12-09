# Streamlit Arayüzü

Eğitilmiş Lojistik Regresyon ve Karar Ağacı modellerini kullanarak banknotun gerçek mi sahte mi olduğunu tahmin eden basit bir demonstrasyon uygulamasıdır.

## Sayfalar

| Sayfa | İçerik |
|---|---|
| Banknot Tahmini | Dört özelliği girip iki modelin sonucunu yan yana karşılaştırma, olasılıklar, modellerin karar gerekçeleri ve test sonuçları |
| Veri Seti Bilgisi | Veri setinin kaynağı, boyutu, sınıf dağılımı, ön işleme ve eğitim-test ayrımı |
| Proje Hakkında | Amaç, araştırma sorusu, yöntemler, literatür, kapsam sınırı ve ekip |
| Girdi Nitelikleri | Variance, Skewness, Curtosis ve Entropy özelliklerinin açıklaması |

## Çalıştırma

Proje ana klasöründen:

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

Uygulama `models/` klasöründeki dosyaları kullanır. Dosyalar yoksa ya da scikit-learn sürümü uyumsuzsa, `data/` klasörüne `data_banknote_authentication.txt` dosyasını koyup modelleri yeniden oluşturun:

```bash
python src/ModelKaydet.py
```

## Kapsam Sınırı

Uygulama banknot fotoğrafı üzerinden tespit yapmaz; yalnızca önceden çıkarılmış dört sayısal özelliği kullanır. Eğitim ve gösterim amaçlıdır, gerçek banknot doğrulaması için kullanılamaz.
