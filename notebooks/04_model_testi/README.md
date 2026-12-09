# 04 - Model Testi

Bu klasörde, Lojistik Regresyon ve Karar Ağacı modellerinin eğitimde kullanılmamış aynı 270 banknot üzerindeki test çalışmaları yer alır. Her notebook, test kayıtlarının gerçek sınıflarını ve model tahminlerini kaydeder. Bu kayıtlar, iki modelin performansını karşılaştırmak için kullanılır.

## Test çalışmaları

| Model | Sorumlu | Notebook | Google Colab |
|---|---|---|---|
| Lojistik Regresyon | İbrahim Alo | [Lojistik_Regresyon_Test.ipynb](Lojistik_Regresyon_Test.ipynb) | [Colab'da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Lojistik_Regresyon_Test.ipynb) |
| Karar Ağacı | Miraç Ahmet Yaşar | [Karar_Agaci_Test.ipynb](Karar_Agaci_Test.ipynb) | [Colab'da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Karar_Agaci_Test.ipynb) |

## Ortak test koşulları

Tekrarlanan 24 satır kaldırıldıktan sonra kalan 1.348 kayıt, sınıf oranları korunarak (`stratify=y`, `random_state=42`) 1.078 eğitim ve 270 test kaydına ayrılmıştır. Test kümesinde 148 gerçek ve 122 sahte banknot bulunur.

Lojistik Regresyon, eğitim kümesinden öğrenilen ölçekle dönüştürülmüş test girdilerini (`X_test_scaled`) kullanır. Karar Ağacı aynı kayıtların ölçeklendirilmemiş değerlerini (`X_test`) kullanır.

## Test sonuçları

| Model | Yakalanan sahte banknot | Gerçek olduğu hâlde sahte denilen | Sahte olduğu hâlde gerçek denilen | Toplam doğru tahmin |
|---|---:|---:|---:|---:|
| Lojistik Regresyon | 122 / 122 | 4 | 0 | 266 / 270 |
| Karar Ağacı | 122 / 122 | 0 | 0 | 270 / 270 |

Lojistik Regresyon toplam 126 banknota “sahte” demiştir. Bunların 122'si sahte, 4'ü gerçektir. Karar Ağacı ise bu test kümesindeki 122 sahte ve 148 gerçek banknotun tamamını doğru sınıflandırmıştır.

## Kaydedilen dosyalar

| Çıktı | İçerik | Lojistik Regresyon | Karar Ağacı |
|---|---|---|---|
| `test_tahminleri.csv` | Her test kaydının indeksi, gerçek sınıfı ve modelin tahmini | [CSV](../../outputs/model_testi/lojistik_regresyon/test_tahminleri.csv) | [CSV](../../outputs/model_testi/karar_agaci/test_tahminleri.csv) |
| `test_ozeti.csv` | Eğitim ve test kümelerinin sınıf dağılımları ile sınıf bazında doğru ve yanlış tahmin sayıları | [CSV](../../outputs/model_testi/lojistik_regresyon/test_ozeti.csv) | [CSV](../../outputs/model_testi/karar_agaci/test_ozeti.csv) |

## Google Colab'da çalıştırma

1. Tablodan çalıştırmak istediğiniz test notebook'unu Colab'da açın ve **Çalışma zamanı → Tümünü çalıştır** seçeneğini kullanın.
2. Dosya yükleme hücresinde `data_banknote_authentication.txt` ile [Preprocessing.py](../../src/Preprocessing.py) dosyalarını seçin. Aynı adımda test edeceğiniz modele ait üçüncü dosyayı da ekleyin:
   - **Lojistik Regresyon** için [LogisticRegressionModel.py](../../src/LogisticRegressionModel.py)
   - **Karar Ağacı** için [DecisionTreeModel.py](../../src/DecisionTreeModel.py)
3. Notebook, modeli eğitim kümesinde yeniden eğitir, test tahminlerini üretir ve sonuçların tutarlılığını kontrol eder. Son hücreler tamamlandığında iki CSV dosyasını Colab'ın **Dosyalar** panelinden indirebilirsiniz.

[Model eğitimi](../03_model_egitimi/README.md) · [Veri seti](../../data/README.md) · [Deney çıktıları](../../outputs/README.md)
