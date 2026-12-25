# 💵 Sahte Banknot Tespiti

Marmara Üniversitesi · Yazılım Mühendisliği Temelleri · 2026–2027 Güz  
**Proje ekibi** · Miraç Ahmet Yaşar, Muhammet Buğra Ahat ve İbrahim Alo

Lojistik Regresyon ve Karar Ağacı modelleri, banknot görüntülerinden çıkarılmış dört sayısal özelliği kullanarak banknotu gerçek veya sahte olarak sınıflandırır. İki model aynı 270 kayıtta test edildi. Lojistik Regresyon 266, Karar Ağacı 270 kaydı doğru sınıflandırdı. Streamlit arayüzü yayında.

## 💻 Uygulamayı Deneyin

Uygulama, Streamlit Community Cloud üzerinden herhangi bir kurulum gerektirmeden kullanılabilir.

**[Canlı Demoyu Aç](https://sahte-banknot-tespiti.streamlit.app/)**

Uygulamanın özellikleri ve kullanım adımları için [Uygulama Rehberi](app/README.md) bölümünü inceleyebilirsiniz.

## 🗂️ 1. Dosya Düzeni

| Klasör / Dosya | İçerik |
|---|---|
| [`app/`](app/) | Streamlit arayüzü ve [uygulama rehberi](app/README.md) |
| [`data/`](data/) | Veri setinin [kaynağı, özellikleri ve lisans bilgileri](data/README.md) |
| [`docs/`](docs/) | [Ara rapor, UML tasarım raporu ve haftalık raporlar](docs/raporlar/) ile [UML diyagramları](docs/uml/) |
| [`models/`](models/) | Eğitilmiş Lojistik Regresyon ve Karar Ağacı modelleri ile model bilgileri |
| [`notebooks/`](notebooks/) | [Veri keşfi](notebooks/01_veri_kesfi/), [ön işleme](notebooks/02_veri_on_isleme/), [model eğitimi](notebooks/03_model_egitimi/) ve [model testi](notebooks/04_model_testi/) için Colab defterleri |
| [`outputs/`](outputs/) | İki modelin [kayıt bazında tahminleri ve test özetleri](outputs/model_testi/) (CSV) |
| [`src/`](src/) | Veri hazırlama, model eğitimi, test ve model kaydetme işlemlerinde kullanılan [Python modülleri](src/README.md) |
| [`tests/`](tests/) | [9 pytest senaryosu](tests/test_banknot.py), [çalıştırma rehberi](tests/README.md), [test bağımlılıkları](tests/requirements-test.txt) ve [HTML test raporu](tests/pytest.html) |
| [`requirements.txt`](requirements.txt) | Uygulamanın çalışması için gereken Python paketleri |
| [`.gitignore`](.gitignore) | Git’in izleme dışında bıraktığı dosya ve klasörler |
| [`README.md`](README.md) | Projenin amacı, yöntemleri, sonuçları ve ilgili dosyalara bağlantılar |

## 📌 2. Proje Hakkında

Bu dönem projesinde ekip, UCI *Banknote Authentication* veri seti üzerinde iki sınıflandırma yöntemini karşılaştırdı. Çalışma, yazılım tasarımı ve keşifsel veri analizinden model eğitimine, ortak test kümesinde değerlendirmeye ve kullanıcı arayüzüne kadar uzanır.

## 🎯 3. Problem Tanımı ve Amaç

**Araştırma sorusu.** Lojistik Regresyon ve Karar Ağacı aynı banknotlar üzerinde nasıl bir sınıflandırma performansı gösteriyor? İki model hangi tür hataları yapıyor?

Bu soruyu incelemek için iki modeli aynı eğitim kayıtlarıyla eğittik. Ardından her test kaydı için tahmini, gerçek sınıf etiketiyle karşılaştırdık. Bu yöntem, bir modelin sahte bir banknotu kaçırdığı durumlarla gerçek bir banknotu sahte olarak işaretlediği durumları ayrı ayrı saymayı sağlar. Çalışma, sınıflandırma yöntemlerini inceleyen öğrenciler, araştırmacılar ve yazılım geliştiricilere yöneliktir.

## 🚀 4. Proje Kapsamı ve Öncelikler

| Öncelik | Çalışma | Durum |
|---|---|---|
| Must Have | En az üç akademik çalışmayı karşılaştırmak ve yöntem seçimini gerekçelendirmek | Literatür karşılaştırması ve yöntem seçimi belgelendi. |
| Must Have | Veri setini edinmek, kaynağını ve lisansını doğrulamak, eksik ve tekrarlanan kayıtları incelemek | Veri incelemesi ve ön işleme tamamlandı. |
| Must Have | İki modeli eğitmek ve aynı test kümesinde değerlendirmek | Eğitim notebook’ları, kayıt bazında tahminler ve test özetleri depoda. |
| Must Have | Performans ölçütlerini, karşılaştırmalı grafikleri ve bilimsel değerlendirmeyi nihai raporda sunmak | İki modelin doğruluk, kesinlik, duyarlılık ve F1 değerleri karşılaştırıldı. Hata türleri nihai raporda yorumlandı. |
| Should Have | Dört sayısal girdiyle tahmin yapan bir Streamlit arayüzü geliştirmek | Tamamlandı. Arayüz aynı girdide iki modelin sonuçlarını gösteriyor. |

**Kapsam sınırı.** Uygulama eğitim amaçlıdır ve önceden çıkarılmış dört sayısal özelliği kullanır. Fotoğraf yükleme, kameradan görüntü alma, görüntüden özellik çıkarma ve fiziksel banknot doğrulama proje kapsamı dışındadır.

**Proje yönetimi.** Ekip, çevik geliştirme yaklaşımıyla görevleri veri hazırlama, model geliştirme, test ve raporlama aşamalarına ayırdı. Sorumlular ve kabul kriterleri GitHub Issues üzerinde tanımlandı. Görevlerin ilerleyişi GitHub Projects üzerindeki Kanban panosunda izlendi.

## 📂 5. Kullanılan Veri Seti

UCI *Banknote Authentication* veri seti 1.372 kayıt içerir. Girdiler `variance`, `skewness`, `curtosis` ve `entropy` özellikleridir. Hedef sütunu `class`, projede `0 = gerçek` ve `1 = sahte` olarak kullanılır.

Eksik değer bulunmadı. Tekrarlanan 24 satır çıkarıldıktan sonra kalan 1.348 kayıt, sınıf oranları korunarak 1.078 eğitim ve 270 test kaydına ayrıldı (`test_size=0.20`, `random_state=42`, `stratify=y`). İki model aynı kayıtları kullandı. Lojistik Regresyon için standartlaştırma parametreleri yalnızca eğitim kümesinden öğrenildi. Karar Ağacı ölçeklendirilmemiş değerlerle eğitildi.

Dersin teslim kuralı gereği ham veri depoda tutulmaz. Eğitim ve test notebook’larını yeniden çalıştırmak için `data_banknote_authentication.txt` dosyasını [UCI’dan](https://archive.ics.uci.edu/dataset/267/banknote+authentication) indirebilirsiniz. Canlı demo depodaki eğitilmiş modelleri yükler. [Veri seti dokümantasyonu](data/README.md)

## 🧠 6. Seçilen Makine Öğrenmesi Yöntemleri

### Literatür karşılaştırması

| Araştırma | Veri seti | Bildirilen doğruluk | Sonuçları yorumlarken |
|---|---|---|---|
| Rashid (2020) [1] | Banknote Authentication | Lojistik Regresyon %98,79 · Karar Ağacı %98,05 · Random Forest %99,30 | Kongre özetinde deney ayarları ayrıntılı açıklanmamıştır. |
| Khairy ve arkadaşları (2021) [2] | UCI Banknote Authentication | Lojistik Regresyon %99,10 · k-NN %99,90 · Random Forest %99,30 | Çalışmada 10 katlı çapraz doğrulama kullanılmıştır. |
| Eşidir ve arkadaşları (2025) [3] | UCI Banknote Authentication | Lojistik Regresyon %99,30 · Random Forest %99,60 · XGBoost %99,60 | Karşılaştırma bu veri setini ve üç algoritmayı kapsar. |

### Yöntem seçimi

Lojistik Regresyon, özelliklerin ağırlıklı toplamından bir sınıf olasılığı hesaplar. Karar Ağacı, özellik değerlerini öğrenilmiş eşiklerle karşılaştırır. Aynı kayıtlar üzerinde bu iki yaklaşımın verdiği kararları incelemek ve literatürde bildirilen sonuçlardan hareketle her iki yöntemin de %95 doğruluğu aşacağı hipotezini sınamak için bu modeller seçildi.

## 📊 7. Gerçekleştirilen Çalışmalar

### Ortak test kümesindeki sonuçlar

Test kümesinde **148 gerçek** ve **122 sahte** banknot vardır.

| Model | Doğru tahmin | Kaçırılan sahte | Sahte olarak işaretlenen gerçek | Doğruluk | Kayıtlı sonuç |
|---|---:|---:|---:|---:|---|
| Lojistik Regresyon | 266 / 270 | 0 | 4 | %98,52 | [Test özeti (CSV)](outputs/model_testi/lojistik_regresyon/test_ozeti.csv) |
| Karar Ağacı | 270 / 270 | 0 | 0 | %100 | [Test özeti (CSV)](outputs/model_testi/karar_agaci/test_ozeti.csv) |

Her iki model de 122 sahte banknotun tamamını yakaladı. Lojistik Regresyon toplam 126 banknota “sahte” dedi ve bunların dördü gerçekti. Karar Ağacı bu ayrımda iki sınıfı da hatasız ayırdı. Oranlar bu 270 test kaydına aittir. Karar Ağacı’nın parametre seçiminde, yalnızca eğitim kümesi üzerinde yapılan 5 katlı çapraz doğrulamanın doğruluğu %98,42’dir.

### Çalışmalar ve ilgili dosyalar

| Çalışma | Kapsam | İlgili dosyalar |
|---|---|---|
| UML ve sistem tasarımı | Aktörler, sınıflar ve uygulamanın işlem akışı | [Use Case](docs/uml/png/use_case.png) · [Activity](docs/uml/png/activity%20diagram.png) · [Class](docs/uml/png/class_diagram_updated.drawio.png) · [UML tasarım raporu](docs/raporlar/UML_Tasarim_Raporu.pdf) |
| Keşifsel veri analizi | 1.372 kaydın kalite kontrolleri, özet istatistikleri ve grafikleri | [Notebook](notebooks/01_veri_kesfi/Hafta6_Ogrenci_Proje_Veri_Analizi_Sablonu.ipynb) · [Colab’da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/01_veri_kesfi/Hafta6_Ogrenci_Proje_Veri_Analizi_Sablonu.ipynb) · [Dokümantasyon](notebooks/01_veri_kesfi/README.md) |
| Ara rapor | Vize dönemine kadar tamamlanan araştırma, tasarım ve geliştirme çalışmaları | [Ara rapor (DOCX)](docs/raporlar/Ara_Rapor.docx) |
| Veri hazırlama ve ön işleme | Tekrarların kaldırılması, ortak veri ayrımı ve standartlaştırma | [Notebook](notebooks/02_veri_on_isleme/On_Isleme.ipynb) · [Colab’da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/02_veri_on_isleme/On_Isleme.ipynb) · [Dokümantasyon](notebooks/02_veri_on_isleme/README.md) · [Python modülü](src/Preprocessing.py) |
| Lojistik Regresyon eğitimi | Standartlaştırılmış girdilerle eğitim, yakınsama ve örnek tahmin kontrolü | [Notebook](notebooks/03_model_egitimi/Lojistik_Regresyon.ipynb) · [Colab’da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/03_model_egitimi/Lojistik_Regresyon.ipynb) · [Dokümantasyon](notebooks/03_model_egitimi/README.md) · [Python modülü](src/LogisticRegressionModel.py) |
| Karar Ağacı eğitimi | Eğitim kümesinde çapraz doğrulamayla parametre seçimi ve karar kurallarının incelenmesi | [Notebook](notebooks/03_model_egitimi/Karar_Agaci.ipynb) · [Colab’da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/03_model_egitimi/Karar_Agaci.ipynb) · [Dokümantasyon](notebooks/03_model_egitimi/README.md) · [Python modülü](src/DecisionTreeModel.py) |
| Lojistik Regresyon testi | Standartlaştırılmış test girdilerinden tahmin üretimi ve sınıf bazında hata sayımı | [Notebook](notebooks/04_model_testi/Lojistik_Regresyon_Test.ipynb) · [Colab’da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Lojistik_Regresyon_Test.ipynb) · [Dokümantasyon](notebooks/04_model_testi/README.md) · [Ham sonuçlar](outputs/model_testi/lojistik_regresyon/) |
| Karar Ağacı testi | Aynı test kayıtlarında ölçeklendirilmemiş girdilerle tahmin üretimi ve sınıf bazında hata sayımı | [Notebook](notebooks/04_model_testi/Karar_Agaci_Test.ipynb) · [Colab’da aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Karar_Agaci_Test.ipynb) · [Dokümantasyon](notebooks/04_model_testi/README.md) · [Ham sonuçlar](outputs/model_testi/karar_agaci/) |
| Streamlit arayüzü | İki modelin aynı girdi için ürettiği sonuçların ve karar gerekçelerinin gösterimi | [Çalıştırma rehberi](app/README.md) · [Kaynak kod](app/app.py) · [Model kaydetme betiği](src/ModelKaydet.py) |

[Ortak test modülü](src/ModelTesting.py) iki modeli de değerlendirebilir. [Kaynak kod rehberi](src/README.md) ve [çıktı rehberi](outputs/README.md), yeniden kullanılabilir modülleri ve kayıtlı test dosyalarını açıklar.

## 🛠️ 8. Kullanılan Araçlar ve Teknolojiler

Proje kapsamında veri analizi, model geliştirme, yazılım tasarımı, sürüm yönetimi ve ekip koordinasyonu için çeşitli araçlar ve teknolojiler kullanıldı.

### 💻 Uygulamalar ve Platformlar

| Uygulama / Platform | Kullanım Amacı |
|---|---|
| **Google Colab** | Python kodlarının çalıştırılması, veri analizi ve grafiklerin oluşturulması |
| **Jupyter Notebook (.ipynb)** | Kodların, açıklamaların ve analiz çıktılarının bir arada tutulması |
| **GitHub** | Proje dosyalarının yönetimi ve sürüm kontrolü |
| **GitHub Issues** | Görevlerin tanımlanması, sorumlulukların ve kabul kriterlerinin belirlenmesi |
| **GitHub Projects (Kanban)** | Görevlerin planlanması ve proje ilerleyişinin takip edilmesi |
| **draw.io / diagrams.net** | Use Case, Activity ve Class diyagramlarının hazırlanması |

### 🐍 Programlama Dili ve Kütüphaneler

| Teknoloji | Kullanım Amacı | Durum |
|---|---|---|
| **Python** | Veri işleme, makine öğrenmesi ve sınıflandırma uygulamaları | Kullanıldı |
| **pandas** | Veri setinin okunması, düzenlenmesi ve istatistiksel analizi | Kullanıldı |
| **Matplotlib** | Veri analizinin grafiklerle görselleştirilmesi | Kullanıldı |
| **NumPy** | Sayısal işlemler ve veri bütünlüğünün doğrulanması | Kullanıldı |
| Scikit-learn | Eğitim-test ayrımı, özellik standardizasyonu, Lojistik Regresyon ve Karar Ağacı model eğitimi | Kullanıldı |
| **Streamlit** | Eğitilmiş modeller için web tabanlı kullanıcı arayüzü geliştirilmesi | Kullanıldı |

## 👥 9. Proje Ekibi ve Görev Dağılımı

| Ekip üyesi | Sorumluluklar |
|---|---|
| [Miraç Ahmet Yaşar](https://github.com/miracayasar) | Ekip deposunun yönetimi, Karar Ağacı’nın eğitimi ve testi, Streamlit arayüzünün geliştirilmesi ve proje sunumu |
| [İbrahim Alo](https://github.com/ibrahimalo999) | Ortak ön işleme, Lojistik Regresyon’un eğitimi ve testi, ortak test modülü, canlı demonun yayımlanması ve proje sunumu |
| [Muhammet Buğra Ahat](https://github.com/bugrahat) | Ara rapor ve teknik dokümantasyon, iki modelin karşılaştırmalı performans analizi, grafikler ve nihai teknik rapor |

Veri setinin temini, lisans kontrolü, keşifsel veri analizi ve UML diyagramlarının hazırlanması ekibin ortak çalışmalarıdır.

## 📚 10. Kaynakça ve Lisans

1. Rashid, H.-U. (2020). *Performance Analysis of Different Machine Learning Techniques on Banknote Authentication.* 4. Çukurova Uluslararası Bilimsel Araştırmalar Kongresi, Kongre Özet Kitabı, s. 143. [Kongre özet kitabı (PDF)](https://apbseski.mersin.edu.tr/files/fahriozsungur/Scientific_Meetings_017.pdf)
2. Khairy, R. S., Hussein, A. S. ve AlRikabi, H. T. S. (2021). *The Detection of Counterfeit Banknotes Using Ensemble Learning Techniques of AdaBoost and Voting.* International Journal of Intelligent Engineering and Systems, 14(1), 326–339. [DOI](https://doi.org/10.22266/IJIES2021.0228.31)
3. Eşidir, O. V., Bak, G. ve Karadağ, B. (2025). *Finansal ve Medyatik Sahteciliğe Karşı Yapay Zekâ Çözümleri: Banknot Sahteciliği Tespitinde Makine Öğrenmesi Uygulamaları.* Akademik Araştırmalar ve Çalışmalar Dergisi, 17(33), 1066–1076. [Makale](https://dergipark.org.tr/tr/pub/kilisiibfakademik/article/1740385)

**Veri seti** · Lohweg, V. (2012). *Banknote Authentication.* UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C55P57)

Veri seti [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) lisansı altında paylaşılır. Veri yeniden kullanıldığında kaynak ve lisans belirtilir, yapılan değişiklikler açıklanır.
