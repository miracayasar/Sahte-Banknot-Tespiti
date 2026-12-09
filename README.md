# 💵 Sahte Banknot Tespiti

### Marmara Üniversitesi | Yazılım Mühendisliği Temelleri

**Dönem:** 2026–2027 Güz  
**Proje türü:** Makine Öğrenmesi ve Yazılım Mühendisliği  
**Ekip:** Miraç Ahmet Yaşar • Muhammet Buğra Ahat • İbrahim Alo 

**Durum:** Geliştirme aşamasında

---

## 📌 1. Proje Hakkında

Bu proje, banknotlara ait sayısal özellikler kullanılarak **gerçek ve sahte banknotların makine öğrenmesi yöntemleriyle sınıflandırılmasını** amaçlamaktadır.

Çalışmada **UCI Banknote Authentication** veri seti kullanılacak; **Lojistik Regresyon (Logistic Regression)** ve **Karar Ağacı (Decision Tree)** yöntemleri aynı veri seti üzerinde eğitilerek başarıları karşılaştırılacaktır.

Temel kapsam, iki sınıflandırma modelinin eğitilmesi, test edilmesi ve sonuçlarının karşılaştırılmasıdır. İsteğe bağlı geliştirmeler bu temel çalışmadan ayrı değerlendirilecektir.

---

## 🎯 2. Problem Tanımı ve Amaç

### Problem Tanımı

Banknotların gerçek veya sahte olarak sınıflandırılması, çeşitli makine öğrenmesi yöntemleriyle incelenebilen bir sınıflandırma problemidir.

Banknot görüntülerinden önceden çıkarılmış sayısal özellikler kullanılarak farklı algoritmaların sınıflandırma performansı araştırılacaktır.

### Projenin Temel Amacı

Aynı veri seti üzerinde iki makine öğrenmesi modelini:

1. Eğitmek,
2. Eğitimde kullanılmamış verilerle test etmek,
3. Performans ölçütlerini hesaplamak,
4. Sonuçlarını karşılaştırmak,
5. Bulguları bilimsel biçimde raporlamak.

### Araştırma Sorusu

> **Lojistik Regresyon ve Karar Ağacı yöntemleri, UCI Banknote Authentication veri setinde nasıl performans göstermektedir?**

### Hedef Kullanıcı

Temel çalışmanın hedef kullanıcıları, sınıflandırma yöntemlerinin performansını incelemek isteyen öğrenciler, araştırmacılar ve yazılım geliştiricilerdir.

---

## 🚀 3. Proje Kapsamı ve Öncelikler

Proje görevleri, önceliklerine göre **Must Have** ve **Should Have** olarak iki gruba ayrılmıştır.

### ✅ Must Have — Zorunlu Gereksinimler

Projenin tamamlanması için gerekli temel çalışmalar:

- En az üç akademik çalışmayı literatür taraması kapsamında karşılaştırmak ve yöntem seçimini gerekçelendirmek.
- UCI Banknote Authentication veri setine erişim sağlamak.
- Veri setinin kaynağını ve lisansını doğrulamak.
- Verileri Python ortamına yüklemek ve incelemek.
- Eksik ve tekrarlı verileri kontrol etmek.
- Gerekli veri ön işleme adımlarını gerçekleştirmek.
- Eğitim ve test verilerini ayırmak.
- Lojistik Regresyon modelini eğitmek.
- Karar Ağacı modelini eğitmek.
- Modellerin sınıflandırma başarılarını değerlendirmek.

- İki yöntemin sonuçlarını karşılaştırmak.
- Modellerin performans sonuçlarını karşılaştırmalı grafikler ve tablolar aracılığıyla görselleştirmek.
- Elde edilen bulguları bilimsel biçimde raporlamak ve GitHub üzerinde belgelemek.

**Bu bölüm dönem projesinin ana hedefidir.**




### ⭐ Should Have — İsteğe Bağlı Geliştirmeler

Projenin temel gereksinimleri tamamlandıktan sonra, zaman ve teknik olanaklar doğrultusunda aşağıdaki ek geliştirmelerin gerçekleştirilmesi planlanmaktadır:

- **Kullanıcı Arayüzü (Streamlit):** Python ve Streamlit kullanılarak, kullanıcının banknotlara ait dört sayısal özelliği (Variance, Skewness, Curtosis ve Entropy) girebileceği, tahmin işlemini başlatabileceği ve eğitilmiş makine öğrenmesi modelinin sınıflandırma sonucunu görüntüleyebileceği basit bir uygulama geliştirilmesi. Arayüzün en az bir eğitilmiş modelle bütünleşik biçimde çalışması hedeflenmektedir.

- **Alternatif Komut Satırı Arayüzü (CLI):** Streamlit arayüzünün teknik sınırlılıklar veya zaman yetersizliği nedeniyle tamamlanamaması durumunda, aynı temel tahmin işlevini terminal üzerinden gerçekleştiren bir Minimum Uygulanabilir Ürün (MVP) geliştirilmesi.

**Öncelik:** Streamlit tercih edilen arayüzdür. CLI yalnızca alternatif çözüm olarak planlanmıştır.

**Kapsam Sınırı:** Planlanan arayüz doğrudan banknot fotoğrafı üzerinden sahtecilik tespiti gerçekleştirmeyecektir. Uygulama, önceden çıkarılmış dört sayısal özellik üzerinden modelin tahmin yeteneğini göstermek amacıyla hazırlanmış eğitim ve demonstrasyon odaklı bir sistem olacaktır.




### 🚫 Mevcut Kapsamın Dışında

- Banknot fotoğrafı yükleyerek sahte/gerçek tahmini yapmak (önceden düşünülen, sonradan kapsamdan çıkarılan fikir).
- Ham banknot görüntülerinden özellik çıkaran ayrı bir görüntü işleme modeli geliştirmek.
- Farklı para birimlerine ait fotoğrafları tanıyacak bir sistem geliştirmek.
- Web veya mobil uygulama geliştirmeyi zorunlu tutmak.
- Eğitim amaçlı sınıflandırma sonuçlarını gerçek hayatta kesin banknot doğrulaması olarak sunmak.

### 🔄 Proje Geliştirme ve Yönetim Yöntemi

Projenin geliştirme sürecinde **Çevik (Agile) yaklaşım** benimsenmiş, görevlerin planlanması ve takibi için **Kanban yöntemi** tercih edilmiştir.

Bu seçimin temel gerekçesi, makine öğrenmesi çalışmalarının veri analizi, ön işleme, model geliştirme, performans değerlendirme ve raporlama gibi birbirine bağlı aşamalardan oluşmasıdır. Çevik yaklaşım, bu aşamaların yönetilebilir görevlere ayrılmasına ve elde edilen bulgular doğrultusunda geliştirme planının gerektiğinde güncellenmesine olanak tanımaktadır.

Proje görevleri **GitHub Issues** üzerinden tanımlanmakta; sorumlular ve kabul kriterleri belirlenerek **GitHub Projects** panosunda takip edilmektedir. Kanban yöntemi sayesinde iş süreçlerinin görünür kılınması, ekip içi koordinasyonun sağlanması ve proje ilerleyişinin düzenli biçimde izlenmesi amaçlanmaktadır.
---

## 📂 4. Kullanılan Veri Seti

Projede **UCI Banknote Authentication** veri seti kullanılmaktadır. Veri seti, 1.372 banknot kaydına ait dört sayısal özellik ve bir sınıf etiketinden oluşmaktadır.

Bu veriler, Lojistik Regresyon ve Karar Ağacı modellerinin eğitilmesi ve karşılaştırılması amacıyla kullanılacaktır. Veri seti ham banknot fotoğrafları değil, görüntülerden önceden çıkarılmış sayısal özellikler içermektedir.

Dersin teslim kuralları gereği ham veri dosyası GitHub deposuna yüklenmemektedir. Çalıştırmak için veri seti [resmî UCI kaynağından](https://archive.ics.uci.edu/dataset/267/banknote) temin edilip çalışma ortamına yüklenir.

**Veri setinin özellikleri, değişkenleri, kaynağı ve lisans bilgileri:** [Veri Seti Dokümantasyonu](data/README.md)

---

## 🧠 5. Seçilen Makine Öğrenmesi Yöntemleri

### 📚 Literatür Taraması ve Yöntem Seçimi

Sahte banknot tespitinde kullanılacak makine öğrenmesi yöntemlerini belirlemek amacıyla, UCI Banknote Authentication veri seti üzerinde gerçekleştirilen akademik çalışmalar incelenmiştir.

#### Literatür Karşılaştırması

| Araştırma | Problem ve Veri | Yöntem ve Doğruluk (Accuracy) | Sınırlılık |
|---|---|---|---|
| Rashid (2020) [1] | Banknotların gerçek/sahte olarak sınıflandırılması; Banknote Authentication veri seti | Lojistik Regresyon: **%98,79**, Karar Ağacı: **%98,05**, Random Forest: **%99,30** | Erişilebilir kongre özetinde deney ayarları ayrıntılı açıklanmamıştır. |
| Khairy ve arkadaşları (2021) [2] | Sahte banknot tespiti; UCI Banknote Authentication veri seti | Lojistik Regresyon: **%99,10**, k-NN: **%99,90**, Random Forest: **%99,30** | Sonuçlar 10 katlı çapraz doğrulama yöntemiyle elde edilmiştir. |
| Eşidir ve arkadaşları (2025) [3] | Banknot sahteciliğinin tespiti; UCI Banknote Authentication veri seti | Lojistik Regresyon: **%99,30**, Random Forest: **%99,60**, XGBoost: **%99,60** | Çalışma belirli bir veri seti ve üç algoritmayla sınırlandırılmıştır. |

*Tablodaki oranlar ilgili araştırmaların kendi deney sonuçlarıdır.*

#### Yöntem Seçiminin Gerekçesi

Literatür taramasında farklı makine öğrenmesi algoritmalarının banknot sınıflandırmasında yüksek başarı elde ettiği görülmüştür. Özellikle Lojistik Regresyon ve Karar Ağacı yöntemlerinin de yüksek doğruluk oranlarına ulaşabildiği belirlenmiştir.

Bu bulgular doğrultusunda, farklı sınıflandırma yaklaşımlarını temsil eden **Lojistik Regresyon (Logistic Regression)** ve **Karar Ağacı (Decision Tree)** algoritmaları tercih edilmiştir.

Proje kapsamında iki modelin aynı eğitim ve test verileriyle karşılaştırılması hedeflenmektedir. Literatürdeki bulgulara dayanarak her iki modelin de **%95'in üzerinde doğruluk** elde edebileceği hipotezi test edilecektir.





## 📊 6. Gerçekleştirilen Çalışmalar

Proje kapsamında tamamlanan çalışmalar; tasarım belgeleri, veri analizleri, kaynak kodları ve teknik dokümantasyon ile birlikte aşağıda sunulmaktadır.

| Çalışma | Kapsam | İlgili Dosyalar |
|---|---|---|
| **UML ve Sistem Tasarımı** | Sistemin işlevsel, yapısal ve davranışsal özelliklerinin Use Case, Activity ve Class diyagramlarıyla modellenmesi. | [Use Case Diyagramı](docs/uml/png/use_case.png) · [Activity Diyagramı](docs/uml/png/activity%20diagram.png) · [Class Diyagramı](docs/uml/png/class_diagram_updated.drawio.png) · [UML Tasarım Raporu](docs/raporlar/UML_Tasarim_Raporu.pdf) |
| **Keşifsel Veri Analizi (EDA)** | Veri setindeki 1.372 kaydın incelenmesi, veri kalitesinin değerlendirilmesi, temel istatistiklerin hesaplanması ve grafiklerle görselleştirilmesi. | [Notebook](notebooks/01_veri_kesfi/Hafta6_Ogrenci_Proje_Veri_Analizi_Sablonu.ipynb) · [Colab'da Aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/01_veri_kesfi/Hafta6_Ogrenci_Proje_Veri_Analizi_Sablonu.ipynb) · [Dokümantasyon](notebooks/01_veri_kesfi/README.md) |
| **Ara Rapor** | Vize dönemine kadar gerçekleştirilen araştırma, tasarım ve geliştirme çalışmalarının belgelenmesi. | [Ara Rapor](docs/raporlar/Ara_Rapor.docx) |
| **Veri Hazırlama ve Ön İşleme** | Tekrarlanan 24 kaydın kaldırılması, 1.348 temiz kaydın eğitim ve test kümelerine ayrılması, standardizasyon ve ortak veri hazırlama modülünün geliştirilmesi. | [Notebook](notebooks/02_veri_on_isleme/On_Isleme.ipynb) · [Colab'da Aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/02_veri_on_isleme/On_Isleme.ipynb) · [Dokümantasyon](notebooks/02_veri_on_isleme/README.md) · [Python Modülü](src/Preprocessing.py) |
| **Lojistik Regresyon Modelinin Geliştirilmesi** | Modelin 1.078 ölçeklendirilmiş eğitim kaydıyla eğitilmesi, tahmin mekanizmasının doğrulanması ve yeniden kullanılabilir Python modülünün geliştirilmesi. | [Notebook](notebooks/03_model_egitimi/Lojistik_Regresyon.ipynb) · [Colab'da Aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/03_model_egitimi/Lojistik_Regresyon.ipynb) · [Dokümantasyon](notebooks/03_model_egitimi/README.md) · [Python Modülü](src/LogisticRegressionModel.py) |
| **Lojistik Regresyon Modelinin Test Edilmesi** | Modelin ortak test kümesindeki 270 kayıt üzerinde sınanması, ham test sonuçlarının kaydedilmesi ve yeniden kullanılabilir ortak test modülünün geliştirilmesi. | [Notebook](notebooks/04_model_testi/Lojistik_Regresyon_Test.ipynb) · [Colab'da Aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Lojistik_Regresyon_Test.ipynb) · [Dokümantasyon](notebooks/04_model_testi/README.md) · [Python Modülü](src/ModelTesting.py) · [Ham Sonuçlar](outputs/model_testi/lojistik_regresyon/) |
| **Karar Ağacı Modelinin Geliştirilmesi** | Modelin 1.078 eğitim kaydıyla eğitilmesi, hiperparametrelerin eğitim kümesi içinde çapraz doğrulama ile seçilmesi, ağaç kurallarının incelenmesi ve yeniden kullanılabilir Python modülünün geliştirilmesi. | [Notebook](notebooks/03_model_egitimi/Karar_Agaci.ipynb) · [Colab'da Aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/03_model_egitimi/Karar_Agaci.ipynb) · [Dokümantasyon](notebooks/03_model_egitimi/README.md) · [Python Modülü](src/DecisionTreeModel.py) |
| **Karar Ağacı Modelinin Test Edilmesi** | Modelin Lojistik Regresyon ile aynı 270 kayıtlık test kümesinde sınanması ve ham test sonuçlarının kaydedilmesi. | [Notebook](notebooks/04_model_testi/Karar_Agaci_Test.ipynb) · [Colab'da Aç](https://colab.research.google.com/github/miracayasar/Sahte-Banknot-Tespiti/blob/main/notebooks/04_model_testi/Karar_Agaci_Test.ipynb) · [Dokümantasyon](notebooks/04_model_testi/README.md) · [Ham Sonuçlar](outputs/model_testi/karar_agaci/) |
| **Streamlit Kullanıcı Arayüzü** | Eğitilmiş iki modelin karşılaştırmalı tahmin yaptığı, veri seti, proje ve girdi niteliklerini anlatan çok sayfalı arayüz. | [Uygulama](app/app.py) · [Dokümantasyon](app/README.md) · [Model Kaydetme Modülü](src/ModelKaydet.py) |

**Kaynak Kod Dokümantasyonu:** Python modüllerinin görevleri, fonksiyonları ve kullanım örnekleri için [Kaynak Kodlar](src/README.md) bölümünü inceleyebilirsiniz.

**Deney Çıktıları:** Model testi ve performans analizi sonucunda elde edilen dosyalar için [Deney Çıktıları](outputs/README.md) bölümünü inceleyebilirsiniz.

---





## 🛠️ 7. Kullanılan Araçlar ve Teknolojiler

Proje kapsamında veri analizi, model geliştirme, yazılım tasarımı, sürüm yönetimi ve ekip koordinasyonu için çeşitli araçlar ve teknolojiler kullanılmaktadır.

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
| **Python** | Veri işleme, makine öğrenmesi ve sınıflandırma uygulamaları | Kullanılıyor |
| **pandas** | Veri setinin okunması, düzenlenmesi ve istatistiksel analizi | Kullanılıyor |
| **Matplotlib** | Veri analizinin grafiklerle görselleştirilmesi | Kullanılıyor |
| **NumPy** | Sayısal işlemler ve veri bütünlüğünün doğrulanması | Kullanılıyor |
| Scikit-learn | Eğitim-test ayrımı, özellik standardizasyonu, Lojistik Regresyon ve Karar Ağacı model eğitimi | Kullanılıyor |
| **Streamlit** | Eğitilmiş modeller için web tabanlı kullanıcı arayüzü geliştirilmesi | Kullanılıyor |








---


## 👥 8. Proje Ekibi ve Görev Dağılımı

Proje, üç kişilik ekip tarafından yürütülmektedir. Görevler; veri hazırlama, model geliştirme, performans değerlendirme, arayüz geliştirme, proje yönetimi ve dokümantasyon alanlarında paylaştırılmıştır.


### 📋 Genel Görev Dağılımı

| Ekip Üyesi | GitHub | Görev ve Sorumluluklar |
|---|---|---|
| **Miraç Ahmet Yaşar** | [@miracayasar](https://github.com/miracayasar) | GitHub deposunun genel yönetimi, dosya ve sürüm organizasyonu, Karar Ağacı modelinin geliştirilmesi ve performansının ölçülmesi, isteğe bağlı Streamlit kullanıcı arayüzünün veya alternatif CLI uygulamasının geliştirilmesi, sunumların hazırlanması ve gerçekleştirilmesi. |
| **İbrahim Alo** | [@ibrahimalo999](https://github.com/ibrahimalo999) | Veri hazırlama ve ön işleme, Lojistik Regresyon modelinin geliştirilmesi ve performansının ölçülmesi, sunumların hazırlanması ve gerçekleştirilmesi. |
| **Muhammet Buğra Ahat** | [@bugrahat](https://github.com/bugrahat) | Projenin raporlama ve dokümantasyon süreçlerinin yürütülmesi, teknik çalışmaların belgelenmesi, ara raporun hazırlanması, model performanslarının karşılaştırmalı grafikler ve tablolarla görselleştirilmesi ve nihai teknik raporun hazırlanması. |




### 🤝 Ortak Sorumluluklar

- **UML Diyagramlarının Hazırlanması ve Güncellenmesi :** Use Case, Activity ve Class diyagramlarının üç ekip üyesinin ortak katkısıyla hazırlanması, sistemin işlevsel ve yapısal özelliklerinin modellenmesi ve proje kapsamındaki değişiklikler doğrultusunda gerekli güncellemelerin gerçekleştirilmesi. 
- **Veri Setinin Temini ve Keşifsel Veri Analizi (EDA):** UCI Banknote Authentication veri setinin temin edilmesi, kaynağının ve lisans koşullarının doğrulanması; veri yapısının, sayısal özelliklerin, sınıf dağılımının ve veri kalitesinin istatistiksel yöntemlerle incelenmesi. Elde edilen bulguların grafiklerle görselleştirilmesi ve analiz sonuçlarının proje deposunda belgelenmesi



---

## 📚 9. Kaynakça ve Lisans

### Literatür Taramasında Kullanılan Akademik Kaynaklar

**[1]** Rashid, H.-U. (2020). *Performance Analysis of Different Machine Learning Techniques on Banknote Authentication.* 4. Çukurova Uluslararası Bilimsel Araştırmalar Kongresi, Kongre Özet Kitabı, s. 143.  
Bağlantı: https://apbseski.mersin.edu.tr/files/fahriozsungur/Scientific_Meetings_017.pdf

**[2]** Khairy, R. S., Hussein, A. S., & AlRikabi, H. T. S. (2021). *The Detection of Counterfeit Banknotes Using Ensemble Learning Techniques of AdaBoost and Voting.* International Journal of Intelligent Engineering and Systems, 14(1), 326–339.  
DOI: https://doi.org/10.22266/IJIES2021.0228.31

**[3]** Eşidir, O. V., Bak, G., & Karadağ, B. (2025). *Finansal ve Medyatik Sahteciliğe Karşı Yapay Zekâ Çözümleri: Banknot Sahteciliği Tespitinde Makine Öğrenmesi Uygulamaları.* Akademik Araştırmalar ve Çalışmalar Dergisi, 17(33), 1066–1076.  
Makale: https://dergipark.org.tr/tr/pub/kilisiibfakademik/article/1740385

### Veri Seti Atfı ve Lisans

**Veri seti atfı:**

Lohweg, V. (2012). *Banknote Authentication* [Dataset]. UCI Machine Learning Repository.

https://doi.org/10.24432/C55P57

**Veri seti lisansı:**

Creative Commons Attribution 4.0 International (CC BY 4.0)

https://creativecommons.org/licenses/by/4.0/

Veri seti kullanılırken kaynak ve lisans bilgileri korunacaktır. Veri değiştirilerek paylaşılırsa yapılan değişiklikler de belirtilecektir. Ham veri dosyası GitHub deposunda tutulmamaktadır.

---

**Marmara Üniversitesi — Yazılım Mühendisliği Temelleri | 2026–2027 Güz Dönemi**

*Proje geliştirme süreci devam etmektedir.*
