
# Kaynak Kodlar (Source Code)

Bu klasör, Sahte Banknot Tespiti projesinde geliştirilen yeniden kullanılabilir Python modüllerini içermektedir.

## 1. Veri Ön İşleme Modülü

**Dosya:** [`Preprocessing.py`](Preprocessing.py)

Veri temizleme, eğitim-test ayrımı, standardizasyon ve veri bütünlüğü kontrollerini gerçekleştirir. Her iki model için ortak veri hazırlama altyapısını sağlar.

### Fonksiyonlar

| Fonksiyon | Açıklama |
|---|---|
| `veri_hazirla()` | Veri setini işler ve model geliştirmede kullanılacak verileri döndürür. |

### Döndürülen Veriler

| Veri | Lojistik Regresyon | Karar Ağacı |
|---|---|---|
| Eğitim girdileri | `X_train_scaled` | `X_train` |
| Test girdileri | `X_test_scaled` | `X_test` |
| Eğitim etiketleri | `y_train` | `y_train` |
| Test etiketleri | `y_test` | `y_test` |

Modül ayrıca `scaler` ve `temiz_veri` nesnelerini döndürür. Standardizasyon parametreleri yalnızca eğitim verileri üzerinden öğrenilir.

### Kullanım

Google Colab ortamına `Preprocessing.py` ve `data_banknote_authentication.txt` dosyalarını yükleyerek aşağıdaki kodu çalıştırabilirsiniz.

```python
from Preprocessing import veri_hazirla

veriler = veri_hazirla("data_banknote_authentication.txt")
```

## 2. Lojistik Regresyon Modülü

**Dosya:** [`LogisticRegressionModel.py`](LogisticRegressionModel.py)

Ortak ön işleme modülünü kullanarak Lojistik Regresyon modelini oluşturur, ölçeklendirilmiş eğitim verileriyle eğitir ve tahmin mekanizmasını doğrular.

### Fonksiyonlar

| Fonksiyon | Açıklama |
|---|---|
| `model_olustur()` | Belirlenen hiperparametrelerle modeli oluşturur. |
| `lojistik_regresyon_egit()` | Veriyi hazırlar, modeli eğitir ve eğitim sonuçlarını döndürür. |
| `tahmin_et()` | Ölçeklendirilmiş girdiler üzerinden sınıf tahmini üretir. |

### Kullanım

Google Colab ortamına `Preprocessing.py`, `LogisticRegressionModel.py` ve `data_banknote_authentication.txt` dosyalarını yükleyerek aşağıdaki kodu çalıştırabilirsiniz.

```python
from LogisticRegressionModel import lojistik_regresyon_egit, tahmin_et

model, veriler, ozet = lojistik_regresyon_egit(
    "data_banknote_authentication.txt"
)

ornek_tahminler = tahmin_et(model, veriler["X_train_scaled"][:5])

print(ornek_tahminler)
```

Eğitim fonksiyonu; eğitilmiş modeli (`model`), hazırlanmış verileri (`veriler`) ve eğitim özetini (`ozet`) döndürür.

Örnek tahminler, modelin tahmin mekanizmasını doğrulamak amacıyla üretilir ve nihai performans sonucunu temsil etmez.

## 3. Ortak Model Testi Modülü

**Dosya:** [`ModelTesting.py`](ModelTesting.py)

Eğitilmiş modelleri ortak test veri kümesi üzerinde sınar, sınıf bazında doğru ve yanlış tahmin sayılarını belirler ve performans analizinde kullanılacak ham sonuçları oluşturur.

### Fonksiyonlar

| Fonksiyon | Açıklama |
|---|---|
| `model_test_et()` | Eğitilmiş modeli test eder ve ham test sonuçlarını döndürür. |
| `sonuclari_kaydet()` | Ham sonuçları CSV dosyalarına kaydeder ve dosya bütünlüğünü doğrular. |

### Kullanım

Çalışma ortamına `ModelTesting.py` dosyasını da yükleyin. Önceden eğitilmiş `model` ve ilgili `veriler` nesnesini kullanarak aşağıdaki kodu çalıştırabilirsiniz.

```python
from ModelTesting import model_test_et, sonuclari_kaydet

test_tahminleri, test_ozeti = model_test_et(
    model,
    veriler,
    "data_banknote_authentication.txt",
    olcekli=True
)

sonuclari_kaydet(
    test_tahminleri,
    test_ozeti,
    "test_sonuclari"
)
```

| Model | Ölçeklendirme parametresi |
|---|---|
| Lojistik Regresyon | `olcekli=True` |
| Karar Ağacı | `olcekli=False` |

### Oluşturulan Dosyalar

| Dosya | Açıklama |
|---|---|
| `test_tahminleri.csv` | Test kayıtlarının indeksleri, gerçek sınıfları ve tahmin edilen sınıfları |
| `test_ozeti.csv` | Veri dağılımları ve sınıf bazında doğru ve yanlış tahmin sayıları |

Modül, Lojistik Regresyon modelinin kayıtlı test sonuçlarıyla karşılaştırılarak doğrulanmıştır.

Performans ölçütlerinin hesaplanması ve modellerin karşılaştırılması bu modülün kapsamı dışındadır.

## İlgili Dokümantasyon

- [Veri Ön İşleme Çalışması](../notebooks/02_veri_on_isleme/)
- [Model Eğitimi Çalışması](../notebooks/03_model_egitimi/)
- [Model Testi Çalışmaları](../notebooks/04_model_testi/)
- [Deney Çıktıları](../outputs/README.md)
- [Veri Seti Açıklaması](../data/README.md)
- [Ana Proje Sayfası](../README.md)
