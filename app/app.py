"""Sahte Banknot Tespiti | Streamlit arayüzü.

Çalıştırma (proje ana klasöründen):
    streamlit run app/app.py

Gerekli dosyalar: models/lojistik_regresyon.joblib, models/karar_agaci.joblib, models/meta.json
(yoksa önce `python src/ModelKaydet.py` çalıştırılmalıdır).
"""

import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

KOK = Path(__file__).resolve().parent.parent
MODEL_KLASORU = KOK / "models"

ETIKET = {0: "GERÇEK", 1: "SAHTE"}

OZELLIK_BILGI = {
    "variance": {
        "ad": "Variance (Varyans)",
        "kisa": "Görüntünün parlaklık değerlerinin ortalamadan ne kadar saçıldığı.",
        "uzun": "Banknot görüntüsüne dalgacık dönüşümü uygulandıktan sonra elde edilen katsayıların "
                "varyansıdır. Değer büyükse görüntüde belirgin desen/kontrast değişimleri vardır; "
                "küçük veya negatifse görüntü daha düzgün ve az ayrıntılıdır.",
    },
    "skewness": {
        "ad": "Skewness (Çarpıklık)",
        "kisa": "Değerlerin dağılımının hangi yöne doğru asimetrik olduğu.",
        "uzun": "Dalgacık katsayılarının dağılımının simetriden sapmasını ölçer. Pozitif değer dağılımın "
                "sağ kuyruğunun uzun olduğunu, negatif değer sol kuyruğun uzun olduğunu, sıfıra yakın "
                "değer ise dağılımın yaklaşık simetrik olduğunu gösterir.",
    },
    "curtosis": {
        "ad": "Curtosis (Basıklık)",
        "kisa": "Dağılımın ne kadar sivri/uç değerlere yatkın olduğu.",
        "uzun": "Dağılımın kuyruklarının ve tepe noktasının ne kadar belirgin olduğunu ölçer. Yüksek değer "
                "dağılımın sivri olduğunu ve uç değerlerin fazla bulunduğunu, düşük değer ise daha yayvan "
                "bir dağılım olduğunu gösterir. (Veri setindeki yazım: *curtosis*.)",
    },
    "entropy": {
        "ad": "Entropy (Entropi)",
        "kisa": "Görüntüdeki düzensizlik / bilgi yoğunluğu.",
        "uzun": "Görüntünün piksel değerlerindeki rastgelelik düzeyini ölçer. Değer büyüdükçe görüntü daha "
                "karmaşık ve düzensizdir. Bu projede dört özellik arasında sınıfı ayırmaya en az katkı "
                "yapan özellik entropidir.",
    },
}


# ----------------------------------------------------------------------------
# Yükleme
# ----------------------------------------------------------------------------
@st.cache_resource(show_spinner=False)
def modelleri_yukle():
    lr = joblib.load(MODEL_KLASORU / "lojistik_regresyon.joblib")
    dt = joblib.load(MODEL_KLASORU / "karar_agaci.joblib")
    meta = json.loads((MODEL_KLASORU / "meta.json").read_text(encoding="utf-8"))
    return lr, dt, meta


def tahmin_yap(lr, dt, deger_sozlugu, ozellikler):
    """Her iki modelden de sınıf ve 'sahte olma' olasılığı üretir."""
    girdi = pd.DataFrame([deger_sozlugu], columns=ozellikler)

    lr_x = lr["scaler"].transform(girdi)
    lr_sinif = int(lr["model"].predict(lr_x)[0])
    lr_p = float(lr["model"].predict_proba(lr_x)[0][1])

    dt_model = dt["model"]
    dt_sinif = int(dt_model.predict(girdi)[0])
    dt_p = float(dt_model.predict_proba(girdi)[0][1])

    return {"lr": (lr_sinif, lr_p), "dt": (dt_sinif, dt_p)}


def karar_yolu(dt_model, deger_sozlugu, ozellikler):
    """Karar Ağacı'nın girdi için izlediği kuralları metin olarak döndürür."""
    girdi = pd.DataFrame([deger_sozlugu], columns=ozellikler)
    agac = dt_model.tree_
    adimlar = []
    for dugum in dt_model.decision_path(girdi).indices:
        if agac.children_left[dugum] == agac.children_right[dugum]:  # yaprak
            continue
        ozellik = ozellikler[agac.feature[dugum]]
        esik = agac.threshold[dugum]
        deger = deger_sozlugu[ozellik]
        isaret = "≤" if deger <= esik else ">"
        adimlar.append(f"`{ozellik}` = {deger:.3f} {isaret} {esik:.3f}")
    return adimlar


# ----------------------------------------------------------------------------
# Sayfalar
# ----------------------------------------------------------------------------
def sayfa_tahmin(lr, dt, meta):
    st.title("💵 Banknot Tahmini")
    st.write(
        "Banknot görüntüsünden önceden çıkarılmış **dört sayısal özelliği** girin; "
        "**Lojistik Regresyon** ve **Karar Ağacı** modelleri banknotun gerçek mi sahte mi "
        "olduğunu tahmin etsin ve sonuçlar yan yana karşılaştırılsın."
    )

    ozellikler = meta["ozellikler"]
    aralik = meta["aralik"]

    # Varsayılan değerler (ilk açılış): gerçek örnek
    for k in ozellikler:
        st.session_state.setdefault(f"in_{k}", float(meta["ornekler"]["0"][k]))

    def ornek_doldur(sinif):
        for k in ozellikler:
            st.session_state[f"in_{k}"] = float(meta["ornekler"][sinif][k])

    st.subheader("1. Özellik değerleri")
    b1, b2, _ = st.columns([1, 1, 2])
    b1.button("Örnek: gerçek banknot", on_click=ornek_doldur, args=("0",), use_container_width=True)
    b2.button("Örnek: sahte banknot", on_click=ornek_doldur, args=("1",), use_container_width=True)
    st.caption("Örnekler, modellerin eğitiminde kullanılmayan test kümesinden alınmıştır. "
               "Özelliklerin anlamı için *Girdi Nitelikleri* sayfasına bakın.")

    kolonlar = st.columns(4)
    degerler = {}
    for kolon, k in zip(kolonlar, ozellikler):
        alt, ust = aralik[k]
        degerler[k] = kolon.number_input(
            OZELLIK_BILGI[k]["ad"],
            step=0.1,
            format="%.4f",
            key=f"in_{k}",
            help=f"Veri setindeki aralık: {alt:.2f} ile {ust:.2f}",
        )

    disinda = [k for k in ozellikler if not (aralik[k][0] <= degerler[k] <= aralik[k][1])]
    if disinda:
        st.warning(
            "Şu değerler eğitim veri setinin gözlenen aralığının dışında: "
            + ", ".join(f"**{k}**" for k in disinda)
            + ". Modeller bu bölgede güvenilir olmayabilir."
        )

    st.subheader("2. Sonuç")
    if not st.button("Tahmin et", type="primary"):
        st.info("Değerleri girip **Tahmin et** düğmesine basın.")
        return

    sonuc = tahmin_yap(lr, dt, degerler, ozellikler)
    (lr_s, lr_p), (dt_s, dt_p) = sonuc["lr"], sonuc["dt"]

    k1, k2 = st.columns(2)
    for kolon, baslik, sinif, p in [
        (k1, "Lojistik Regresyon", lr_s, lr_p),
        (k2, "Karar Ağacı", dt_s, dt_p),
    ]:
        with kolon:
            with st.container(border=True):
                st.markdown(f"#### {baslik}")
                if sinif == 1:
                    st.error(f"## {ETIKET[1]}")
                else:
                    st.success(f"## {ETIKET[0]}")
                st.metric("Sahte olma olasılığı", f"%{p * 100:.1f}")
                st.progress(min(max(p, 0.0), 1.0))

    if lr_s == dt_s:
        st.success(f"İki model de aynı sonuca ulaştı: **{ETIKET[lr_s]}**.")
    else:
        st.warning(
            "**Modeller farklı sonuç verdi.** "
            f"Lojistik Regresyon: **{ETIKET[lr_s]}**, Karar Ağacı: **{ETIKET[dt_s]}**. "
            "Bu genellikle değerlerin iki modelin karar sınırının arasında kaldığı anlamına gelir."
        )

    with st.expander("Karar Ağacı bu kararı nasıl verdi?"):
        st.write("Girdiniz ağaçta şu kurallardan geçerek yaprağa ulaştı:")
        for adim in karar_yolu(dt["model"], degerler, ozellikler):
            st.markdown(f"- {adim}")
        st.caption("Karar Ağacı'nın olasılığı, ulaşılan yapraktaki eğitim kayıtlarının oranıdır; "
                   "bu yüzden genellikle %0 veya %100'e çok yakındır.")

    with st.expander("Lojistik Regresyon bu kararı nasıl verdi?"):
        agirlik = pd.DataFrame({
            "Özellik": ozellikler,
            "Ölçeklenmiş değer (z)": lr["scaler"].transform(pd.DataFrame([degerler], columns=ozellikler))[0],
            "Ağırlık": lr["model"].coef_[0],
        })
        agirlik["Katkı (z × ağırlık)"] = agirlik["Ölçeklenmiş değer (z)"] * agirlik["Ağırlık"]
        st.dataframe(agirlik.round(3), hide_index=True, use_container_width=True)
        st.caption(
            f"Katkıların toplamı + sabit terim ({lr['model'].intercept_[0]:.3f}) = z. "
            "Pozitif toplam sahte, negatif toplam gerçek sınıfı yönünde olasılığı artırır."
        )

    st.divider()
    st.subheader("Modellerin test sonuçları (270 test kaydı)")
    satirlar = []
    for ad, anahtar in [("Lojistik Regresyon", "lojistik_regresyon"), ("Karar Ağacı", "karar_agaci")]:
        t = meta["test_sonuclari"][anahtar]
        dogru, yanlis = t["Toplam doğru tahmin"], t["Toplam yanlış tahmin"]
        satirlar.append({
            "Model": ad,
            "Doğru": dogru,
            "Yanlış": yanlis,
            "Doğruluk": f"%{100 * dogru / (dogru + yanlis):.2f}",
            "Gerçek → Sahte sanılan": t["Gerçek 0 - Tahmin 1"],
            "Sahte → Gerçek sanılan": t["Gerçek 1 - Tahmin 0"],
        })
    st.dataframe(pd.DataFrame(satirlar), hide_index=True, use_container_width=True)
    st.caption("Bu sonuçlar tek bir eğitim-test ayrımına (random_state=42) aittir; genel başarı garantisi değildir. "
               "Ayrıntılı performans analizi proje raporunda yer alacaktır.")
    st.caption("⚠️ Bu uygulama eğitim amaçlı bir gösterimdir; gerçek banknot doğrulaması için kullanılamaz.")


def sayfa_veri_seti(meta):
    st.title("📂 Veri Seti Bilgisi")
    st.write(
        "Projede **UCI Banknote Authentication** veri seti kullanılmaktadır. Veri seti ham banknot "
        "fotoğraflarını değil, görüntülerden **önceden çıkarılmış sayısal özellikleri** içerir."
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Ham kayıt", "1.372")
    c2.metric("Temiz kayıt", "1.348")
    c3.metric("Özellik sayısı", "4")
    c4.metric("Eksik değer", "0")

    st.subheader("Genel bilgiler")
    st.table(pd.DataFrame({
        "Özellik": ["Kaynak", "Hazırlayan", "Hedef değişken", "Problem türü", "Tekrarlanan satır", "Lisans"],
        "Bilgi": [
            "UCI Machine Learning Repository",
            "Volker Lohweg (2012)",
            "class (0 = gerçek, 1 = sahte)",
            "İkili sınıflandırma",
            "24 (ön işlemede kaldırıldı)",
            "CC BY 4.0",
        ],
    }).set_index("Özellik"))
    st.markdown(
        "- Resmî sayfa: https://archive.ics.uci.edu/dataset/267/banknote\n"
        "- DOI: https://doi.org/10.24432/C55P57"
    )

    st.subheader("Sınıf dağılımı")
    ham = pd.DataFrame({"Sınıf": ["Gerçek (0)", "Sahte (1)"], "Ham veri": [762, 610],
                        "Temiz veri": [meta["temiz_sinif_sayilari"]["0"], meta["temiz_sinif_sayilari"]["1"]]})
    st.bar_chart(ham.set_index("Sınıf"))
    st.caption("Tekrarlanan 24 satırın tamamı gerçek banknot sınıfındadır; bu yüzden temizlemeden sonra sınıf 0 sayısı 762'den 738'e düşmüştür.")

    st.subheader("Veri hazırlama ve ayrım")
    st.table(pd.DataFrame({
        "Küme": ["Eğitim", "Test", "Toplam"],
        "Sınıf 0 (gerçek)": [590, 148, 738],
        "Sınıf 1 (sahte)": [488, 122, 610],
        "Toplam": [1078, 270, 1348],
    }).set_index("Küme"))
    st.markdown(
        "- Tekrarlanan satırlar kaldırıldı.\n"
        "- %80 eğitim / %20 test ayrımı, `random_state=42` ve sınıf oranları korunarak (`stratify`) yapıldı.\n"
        "- Lojistik Regresyon için özellikler **standardize** edildi (yalnızca eğitim verisinden öğrenilen ölçekleyici ile); "
        "Karar Ağacı ham değerlerle çalışır.\n"
        "- Her iki model de aynı eğitim/test kayıtlarını kullanır, bu da karşılaştırmayı adil kılar."
    )

    st.subheader("Özelliklerin gözlenen aralığı (temiz veri)")
    st.dataframe(pd.DataFrame(
        {"Özellik": meta["ozellikler"],
         "En küçük": [meta["aralik"][k][0] for k in meta["ozellikler"]],
         "En büyük": [meta["aralik"][k][1] for k in meta["ozellikler"]]}
    ), hide_index=True, use_container_width=True)
    st.info("Ham veri dosyası ders teslim kuralları gereği GitHub deposunda bulunmaz; resmî UCI kaynağından indirilir.")


def sayfa_proje():
    st.title("📘 Proje Hakkında")
    st.caption("Marmara Üniversitesi · Yazılım Mühendisliği Temelleri · 2026–2027 Güz")

    st.subheader("Amaç")
    st.write(
        "Banknotlara ait sayısal özellikler kullanılarak **gerçek ve sahte banknotların makine öğrenmesi "
        "yöntemleriyle sınıflandırılması** ve iki yöntemin başarısının karşılaştırılması."
    )
    st.info("**Araştırma sorusu:** Lojistik Regresyon ve Karar Ağacı yöntemleri, UCI Banknote Authentication "
            "veri setinde nasıl performans göstermektedir?")

    st.subheader("Kullanılan yöntemler")
    k1, k2 = st.columns(2)
    with k1:
        with st.container(border=True):
            st.markdown("#### Lojistik Regresyon")
            st.write("Özelliklerin ağırlıklı toplamını sigmoid fonksiyonuyla bir olasılığa çevirir. "
                     "Yorumlanabilir ve hızlıdır; ölçeklenmiş girdi gerektirir.")
    with k2:
        with st.container(border=True):
            st.markdown("#### Karar Ağacı")
            st.write("Özellikleri eşik değerleriyle art arda bölen `eğer-ise` kuralları öğrenir. "
                     "Kuralları doğrudan okunabilir; ölçeklendirme gerektirmez.")

    st.subheader("Çalışma akışı")
    st.markdown(
        "1. Veri setine erişim, kaynak ve lisans doğrulaması\n"
        "2. Keşifsel veri analizi (EDA)\n"
        "3. Veri ön işleme (tekrarlı satırlar, eğitim-test ayrımı, standardizasyon)\n"
        "4. Lojistik Regresyon ve Karar Ağacı modellerinin eğitilmesi\n"
        "5. Modellerin ortak test kümesinde sınanması\n"
        "6. Performans karşılaştırması ve raporlama\n"
        "7. Bu arayüz (isteğe bağlı geliştirme)"
    )

    st.subheader("Literatürdeki sonuçlar")
    st.dataframe(pd.DataFrame({
        "Araştırma": ["Rashid (2020)", "Khairy ve ark. (2021)", "Eşidir ve ark. (2025)"],
        "Lojistik Regresyon": ["%98,79", "%99,10", "%99,30"],
        "Diğer yöntemler": ["Karar Ağacı %98,05 · Random Forest %99,30",
                            "k-NN %99,90 · Random Forest %99,30",
                            "Random Forest %99,60 · XGBoost %99,60"],
    }), hide_index=True, use_container_width=True)
    st.caption("Oranlar ilgili araştırmaların kendi deney sonuçlarıdır. Projenin hipotezi: her iki model de %95'in üzerinde doğruluk elde edebilir.")

    st.subheader("Kapsam sınırı")
    st.warning(
        "Uygulama banknot **fotoğrafı** üzerinden tespit yapmaz; yalnızca önceden çıkarılmış dört sayısal "
        "özelliği kullanır. Eğitim ve gösterim amaçlıdır, gerçek hayatta kesin banknot doğrulaması olarak "
        "sunulamaz."
    )

    st.subheader("Ekip")
    st.table(pd.DataFrame({
        "Ekip üyesi": ["Miraç Ahmet Yaşar", "İbrahim Alo", "Muhammet Buğra Ahat"],
        "Sorumluluk": [
            "Depo yönetimi, Karar Ağacı modeli, arayüz uygulaması",
            "Veri ön işleme, Lojistik Regresyon modeli",
            "Raporlama, dokümantasyon, karşılaştırmalı grafikler",
        ],
    }).set_index("Ekip üyesi"))
    st.markdown("Kaynak kod: https://github.com/miracayasar/Sahte-Banknot-Tespiti")


def sayfa_nitelikler(meta):
    st.title("🔎 Girdi Nitelikleri")
    st.write(
        "Modellere verilen dört özellik, banknot görüntüsüne **dalgacık dönüşümü (wavelet transform)** "
        "uygulanıp dönüşmüş görüntünün istatistiklerinin çıkarılmasıyla elde edilmiştir. "
        "Özellikler doğrudan banknot üzerinde ölçülen fiziksel büyüklükler değil, görüntünün "
        "**istatistiksel özetleridir**."
    )

    for k in meta["ozellikler"]:
        bilgi = OZELLIK_BILGI[k]
        alt, ust = meta["aralik"][k]
        with st.container(border=True):
            st.markdown(f"### {bilgi['ad']}")
            st.markdown(f"**Kısaca:** {bilgi['kisa']}")
            st.write(bilgi["uzun"])
            c1, c2, c3 = st.columns(3)
            c1.metric("Veri setindeki aralık", f"{alt:.2f} … {ust:.2f}")
            c2.metric("Gerçek sınıf ortalaması", f"{meta['sinif_ortalamalari']['0'][k]:.2f}")
            c3.metric("Sahte sınıf ortalaması", f"{meta['sinif_ortalamalari']['1'][k]:.2f}")

    st.subheader("Hangi özellik ne kadar belirleyici?")
    onem = meta["karar_agaci"]["ozellik_onemleri"]
    st.bar_chart(pd.DataFrame({"Önem": onem}))
    st.caption("Karar Ağacı'nın özellik önemleri: bölmelerde en çok kullanılan özellikler daha yüksek önem alır. "
               "Toplam 1'dir.")
    st.markdown(
        "- Tek başına ortalamalar sınıfları kesin ayırmaz; sınıflar arasında önemli örtüşme vardır, "
        "asıl ayrım özelliklerin birlikte değerlendirilmesiyle yapılır.\n"
        "- Gerçek banknotlarda ortalama `variance` ve `skewness` yüksek, sahte banknotlarda düşüktür."
    )


# ----------------------------------------------------------------------------
# Ana akış
# ----------------------------------------------------------------------------
def main():
    st.set_page_config(page_title="Sahte Banknot Tespiti", page_icon="💵", layout="wide")

    try:
        lr, dt, meta = modelleri_yukle()
    except Exception as hata:  # dosya yok veya scikit-learn sürümü uyumsuz
        st.error("Model dosyaları yüklenemedi.")
        st.write("Proje ana klasöründe şu komutu çalıştırarak modelleri yeniden oluşturun:")
        st.code("python src/ModelKaydet.py")
        st.caption(f"Ayrıntı: {hata}")
        st.stop()

    st.sidebar.title("💵 Sahte Banknot Tespiti")
    sayfa = st.sidebar.radio(
        "Sayfa",
        ["Banknot Tahmini", "Veri Seti Bilgisi", "Proje Hakkında", "Girdi Nitelikleri"],
        label_visibility="collapsed",
    )
    st.sidebar.divider()
    st.sidebar.caption("Marmara Üniversitesi · Yazılım Mühendisliği Temelleri\n\nEğitim amaçlı gösterimdir.")

    if sayfa == "Banknot Tahmini":
        sayfa_tahmin(lr, dt, meta)
    elif sayfa == "Veri Seti Bilgisi":
        sayfa_veri_seti(meta)
    elif sayfa == "Proje Hakkında":
        sayfa_proje()
    else:
        sayfa_nitelikler(meta)


main()
