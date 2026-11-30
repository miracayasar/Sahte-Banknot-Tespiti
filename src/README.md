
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

Modül ayrıca `scaler` ve `temiz_veri` nesnelerini döndürür.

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

Fonksiyon; eğitilmiş modeli (`model`), hazırlanmış verileri (`veriler`) ve eğitim özetini (`ozet`) döndürür.

Örnek tahminler, modelin tahmin mekanizmasını doğrulamak amacıyla üretilir ve nihai performans sonucunu temsil etmez.

## İlgili Dokümantasyon

- [Veri Ön İşleme Çalışması](../notebooks/02_veri_on_isleme/)
- [Model Eğitimi Çalışması](../notebooks/03_model_egitimi/)
- [Veri Seti Açıklaması](../data/README.md)
- [Ana Proje Sayfası](../README.md)
