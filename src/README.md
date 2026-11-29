# Kaynak Kodlar (Source Code)

Bu klasör, Sahte Banknot Tespiti projesinde kullanılan yeniden kullanılabilir Python modüllerini içermektedir.

## Mevcut Modüller

| Dosya | Açıklama |
|---|---|
| [`Preprocessing.py`](Preprocessing.py) | Veri temizleme, eğitim-test ayrımı, standardizasyon ve veri bütünlüğü kontrolleri |
| [`LogisticRegressionModel.py`](LogisticRegressionModel.py) | Lojistik Regresyon modelinin oluşturulması, eğitilmesi ve örnek tahmin doğrulaması (`Issue #5`) |

## Veri Ön İşleme Modülünün Kullanımı

Google Colab çalışma ortamına `Preprocessing.py` dosyasını ve orijinal UCI veri setinin `data_banknote_authentication.txt` dosyasını yükleyin.

```python
from Preprocessing import veri_hazirla

veriler = veri_hazirla("data_banknote_authentication.txt")
```

### Model Eğitiminde Kullanılacak Değişkenler

| Veri | Lojistik Regresyon | Karar Ağacı |
|---|---|---|
| Eğitim girdileri | `veriler["X_train_scaled"]` | `veriler["X_train"]` |
| Test girdileri | `veriler["X_test_scaled"]` | `veriler["X_test"]` |
| Eğitim etiketleri | `veriler["y_train"]` | `veriler["y_train"]` |
| Test etiketleri | `veriler["y_test"]` | `veriler["y_test"]` |

Modül, orijinal veri setiyle Google Colab ortamında başarıyla test edilmiştir.

## Lojistik Regresyon Modülünün Kullanımı

Çalışma ortamına `Preprocessing.py`, `LogisticRegressionModel.py` ve `data_banknote_authentication.txt` dosyalarını yükleyin.

```python
from LogisticRegressionModel import lojistik_regresyon_egit, tahmin_et

model, veriler, ozet = lojistik_regresyon_egit("data_banknote_authentication.txt")
ornek_tahminler = tahmin_et(model, veriler["X_train_scaled"][:5])
```

Modül, `Preprocessing.py` üzerinden alınan ölçeklendirilmiş eğitim verisiyle Google Colab ortamında başarıyla test edilmiştir.

## İlgili Dokümantasyon

- [Veri Ön İşleme Çalışması](../notebooks/02_veri_on_isleme/)
- [Model Eğitimi Çalışması](../notebooks/03_model_egitimi/)
- [Veri Seti Açıklaması](../data/README.md)
- [Ana Proje Sayfası](../README.md)
