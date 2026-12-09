# 03 - Model Eğitimi

Bu klasörde, UCI Banknote Authentication veri seti üzerinde Lojistik Regresyon ve Karar Ağacı modellerinin eğitim çalışmaları yer alır. Her iki model de aynı 1.078 eğitim kaydını kullanır. Kalan 270 kayıt, modellerin ortak bir test kümesinde değerlendirilmesi için ayrılmıştır.

## Eğitim çalışmaları

| Model | Sorumlu | Notebook | Google Colab |
|---|---|---|---|
| Lojistik Regresyon | İbrahim Alo | [Lojistik_Regresyon.ipynb](Lojistik_Regresyon.ipynb) | [Colab'da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/03_model_egitimi/Lojistik_Regresyon.ipynb) |
| Karar Ağacı | Miraç Ahmet Yaşar | [Karar_Agaci.ipynb](Karar_Agaci.ipynb) | [Colab'da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/03_model_egitimi/Karar_Agaci.ipynb) |

### Lojistik Regresyon

Model, standartlaştırılmış eğitim girdileriyle (`X_train_scaled`) eğitilir. Standartlaştırma parametreleri yalnızca eğitim kümesinden hesaplanır. Notebook'ta `lbfgs` çözücüsü ve `max_iter=1000` kullanılır. Eğitim sonunda modelin katsayıları, yakınsama durumu ve ilk beş eğitim kaydı için ürettiği tahminler incelenir.

### Karar Ağacı

Model, ölçeklendirilmemiş eğitim girdileriyle (`X_train`) eğitilir. Bölünme ölçütü (`criterion`), en büyük ağaç derinliği (`max_depth`) ve bir yapraktaki en az örnek sayısı (`min_samples_leaf`), yalnızca eğitim kümesi üzerinde 5 katlı çapraz doğrulamayla seçilir. Notebook'ta seçilen ağacın derinliği, yaprak sayısı, karar kuralları ve özellik önemleri incelenir.

## Google Colab'da çalıştırma

1. Tablodan çalıştırmak istediğiniz notebook'u Colab'da açın.
2. **Çalışma zamanı → Tümünü çalıştır** seçeneğini kullanın.
3. Dosya yükleme hücresi açıldığında `data_banknote_authentication.txt` ve [Preprocessing.py](../../src/Preprocessing.py) dosyalarını yükleyin. Her iki eğitim notebook'u da bu iki dosyayı kullanır.

Veri dosyasının kaynağı ve indirme bilgileri [veri seti açıklamasında](../../data/README.md) yer alır. Eğitilen modellerin ortak test kümesindeki sonuçları için [04 - Model Testi](../04_model_testi/README.md) bölümüne bakabilirsiniz.
