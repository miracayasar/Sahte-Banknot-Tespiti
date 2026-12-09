
# Model Testi

Bu klasör, geliştirilen sınıflandırma modellerinin eğitimde kullanılmamış ortak test veri kümesi üzerinde sınanmasına yönelik çalışmaları içermektedir.

## Çalışmanın Amacı

Her iki model için aynı test kayıtları kullanılarak sınıf tahminlerinin üretilmesi, doğru ve yanlış tahmin sayılarının belirlenmesi ve performans analizinde kullanılacak ham sonuçların elde edilmesi amaçlanmaktadır.

## Ortak Deney Koşulları

| Parametre | Değer |
|---|---|
| Temizlenmiş veri sayısı | 1.348 |
| Eğitim kayıtları | 1.078 |
| Test kayıtları | 270 |
| Eğitim-test oranı | %80 - %20 |
| random_state | 42 |
| Sınıf dağılımının korunması | stratify=y |

## Gerçekleştirilen Çalışmalar

| Model | Sorumlu | Notebook |
|---|---|---|
| Lojistik Regresyon | İbrahim Alo | [GitHub](Lojistik_Regresyon_Test.ipynb) · [Colab](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Lojistik_Regresyon_Test.ipynb) |
| Karar Ağacı | Miraç Ahmet Yaşar | [GitHub](Karar_Agaci_Test.ipynb) · [Colab](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Karar_Agaci_Test.ipynb) |

## Lojistik Regresyon Çalışmasının Kullanımı

1. Notebook dosyasını Google Colab ortamında açın.
2. Hücreleri sırasıyla çalıştırın.
3. Dosya yükleme aşamasında orijinal veri setini, `Preprocessing.py` ve `LogisticRegressionModel.py` dosyalarını yükleyin.
4. Doğrulama kontrollerinin tamamlandığını kontrol edin.
5. Oluşturulan CSV dosyalarını indirin.

## Karar Ağacı Çalışmasının Kullanımı

1. Notebook dosyasını Google Colab ortamında açın.
2. Hücreleri sırasıyla çalıştırın.
3. Dosya yükleme aşamasında orijinal veri setini, `Preprocessing.py` ve `DecisionTreeModel.py` dosyalarını yükleyin.
4. Doğrulama kontrollerinin tamamlandığını kontrol edin.
5. Oluşturulan CSV dosyalarını indirin.

Karar Ağacı ölçeklendirilmemiş girdilerle (`X_train`, `X_test`) çalışır; eğitim-test ayrımı Lojistik Regresyon ile aynıdır.

## Kapsam

Bu çalışmalar ham test sonuçlarının elde edilmesiyle sınırlıdır. Performans ölçütlerinin hesaplanması, karşılaştırmalı grafikler ve bilimsel değerlendirme ayrı bir çalışma kapsamında gerçekleştirilecektir.

## İlgili Dokümantasyon

- [Veri Seti](../../data/README.md)
- [Model Eğitimi](../03_model_egitimi/)
- [Kaynak Kodlar](../../src/README.md)
- [Ham Test Sonuçları](../../outputs/README.md)
- [Ana Proje Sayfası](../../README.md)

