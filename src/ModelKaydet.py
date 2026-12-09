"""Sahte Banknot Tespiti | Eğitilmiş modellerin uygulama için kaydedilmesi.

Lojistik Regresyon ve Karar Ağacı modellerini mevcut eğitim modülleriyle eğitir,
`models/` klasörüne kaydeder. Streamlit uygulaması (app/app.py) bu dosyaları kullanır.

Çalıştırma (proje ana klasöründen):
    python src/ModelKaydet.py
"""

import json
import sys
from pathlib import Path

import joblib

sys.path.insert(0, str(Path(__file__).resolve().parent))

from LogisticRegressionModel import lojistik_regresyon_egit
from DecisionTreeModel import karar_agaci_egit
from ModelTesting import model_test_et

KOK = Path(__file__).resolve().parent.parent
VERI_YOLU = KOK / "data" / "data_banknote_authentication.txt"
MODEL_KLASORU = KOK / "models"
OZELLIKLER = ["variance", "skewness", "curtosis", "entropy"]


def main():
    if not VERI_YOLU.is_file():
        raise SystemExit(f"Veri dosyası bulunamadı: {VERI_YOLU}\n"
                         "UCI'dan indirip data/ klasörüne koyun.")
    MODEL_KLASORU.mkdir(exist_ok=True)

    lr, lr_veriler, _ = lojistik_regresyon_egit(str(VERI_YOLU))
    dt, dt_veriler, dt_ozet = karar_agaci_egit(str(VERI_YOLU))

    # Lojistik Regresyon ölçeklendirilmiş girdi bekler: scaler modelle birlikte saklanır.
    joblib.dump({"model": lr, "scaler": lr_veriler["scaler"]},
                MODEL_KLASORU / "lojistik_regresyon.joblib")
    joblib.dump({"model": dt}, MODEL_KLASORU / "karar_agaci.joblib")

    # Test sonuçları (iki model için aynı 270 kayıt)
    sonuc = {}
    for ad, model, veriler, olcekli in [
        ("lojistik_regresyon", lr, lr_veriler, True),
        ("karar_agaci", dt, dt_veriler, False),
    ]:
        _, ozet = model_test_et(model, veriler, str(VERI_YOLU), olcekli=olcekli)
        sonuc[ad] = {k: int(v) for k, v in zip(ozet["bilgi"], ozet["deger"])}

    temiz = lr_veriler["temiz_veri"]
    sinif_ort = temiz.groupby("class")[OZELLIKLER].mean().round(3)

    # Her iki modelin de doğru bildiği, test kümesinden birer örnek (arayüzde "örnek doldur" için)
    Xte, yte = dt_veriler["X_test"], dt_veriler["y_test"]
    lr_tahmin = lr.predict(lr_veriler["X_test_scaled"])
    dt_tahmin = dt.predict(Xte)
    ornekler = {}
    for sinif in (0, 1):
        for i, (idx, y) in enumerate(yte.items()):
            if y == sinif and lr_tahmin[i] == sinif and dt_tahmin[i] == sinif:
                ornekler[str(sinif)] = {k: round(float(Xte.loc[idx, k]), 4) for k in OZELLIKLER}
                break

    meta = {
        "ozellikler": OZELLIKLER,
        "aralik": {k: [round(float(temiz[k].min()), 4), round(float(temiz[k].max()), 4)]
                   for k in OZELLIKLER},
        "sinif_ortalamalari": {str(int(s)): sinif_ort.loc[s].to_dict() for s in sinif_ort.index},
        "temiz_sinif_sayilari": {str(k): int(v) for k, v in temiz["class"].value_counts().sort_index().items()},
        "ornekler": ornekler,
        "test_sonuclari": sonuc,
        "karar_agaci": {
            "en_iyi_parametreler": {k: (None if v is None else v) for k, v in dt_ozet["en_iyi_parametreler"].items()},
            "capraz_dogrulama_dogrulugu": round(dt_ozet["capraz_dogrulama_dogrulugu"], 4),
            "agac_derinligi": dt_ozet["agac_derinligi"],
            "yaprak_sayisi": dt_ozet["yaprak_sayisi"],
            "ozellik_onemleri": {k: round(float(v), 4) for k, v in dt_ozet["ozellik_onemleri"].items()},
        },
    }
    (MODEL_KLASORU / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Modeller kaydedildi:", sorted(p.name for p in MODEL_KLASORU.iterdir()))


if __name__ == "__main__":
    main()
