# 03 - Model Eğitimi

Bu klasör, ortak veri ön işleme modülü (`src/Preprocessing.py`) üzerinden hazırlanan eğitim verileriyle oluşturulan sınıflandırma modellerinin çalışma not defterlerini içerir.

## Dosyalar

* **`Lojistik_Regresyon.ipynb`:** Standartlaştırılmış eğitim verileri (`X_train_scaled`) kullanılarak Lojistik Regresyon modelinin oluşturulması, eğitilmesi, parametrelerinin incelenmesi ve örnek tahmin mekanizmasının doğrulanması adımlarını içerir (`Issue #5`).
* **`Karar_Agaci.ipynb`:** Ölçeklendirilmemiş eğitim verileri (`X_train`) kullanılarak Karar Ağacı modelinin oluşturulması, hiperparametrelerin eğitim kümesi içinde 5 katlı çapraz doğrulama ile seçilmesi, modelin eğitilmesi, ağaç kurallarının incelenmesi ve örnek tahmin mekanizmasının doğrulanması adımlarını içerir.


## Çalıştırma Talimatları

1. İlgili `.ipynb` dosyasını Google Colab ortamında açın.
2. Çalışma ortamına `data_banknote_authentication.txt` veri dosyasını ve `src/Preprocessing.py` modülünü yükleyin (Karar Ağacı notebook'u için ek dosya gerekmez).
3. Üst menüden **Çalışma zamanı → Tümünü çalıştır** seçeneği ile tüm hücreleri sırayla yürütün.

