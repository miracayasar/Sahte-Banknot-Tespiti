
"""Sahte Banknot Tespiti | Ortak model testi modülü."""

from pathlib import Path
import numpy as np
import pandas as pd


def model_test_et(model, veriler, veri_yolu, *, olcekli):
    """Eğitilmiş modeli test eder ve ham sonuçları döndürür."""

    X_test = veriler["X_test"]
    y_test = veriler["y_test"]
    y_train = veriler["y_train"]

    if not X_test.index.equals(y_test.index):
        raise ValueError("Test girdileri ve etiketleri eşleşmiyor.")

    girdiler = (
        veriler["X_test_scaled"] if olcekli else X_test
    )

    y_pred = model.predict(girdiler)

    if len(y_pred) != len(y_test):
        raise ValueError("Tahmin sayısı hatalı.")

    if not np.isin(y_pred, [0, 1]).all():
        raise ValueError("Geçersiz sınıf tahmini.")

    test_tahminleri = pd.DataFrame({
        "kayit_indeksi": y_test.index.to_numpy(),
        "gercek_sinif": y_test.to_numpy(),
        "tahmin_edilen_sinif": y_pred
    })

    gercek = test_tahminleri["gercek_sinif"]
    tahmin = test_tahminleri["tahmin_edilen_sinif"]

    dogru = int((gercek == tahmin).sum())
    yanlis = int((gercek != tahmin).sum())

    sifir_sifir = int(((gercek == 0) & (tahmin == 0)).sum())
    sifir_bir = int(((gercek == 0) & (tahmin == 1)).sum())
    bir_sifir = int(((gercek == 1) & (tahmin == 0)).sum())
    bir_bir = int(((gercek == 1) & (tahmin == 1)).sum())

    ham_sonuclar = {
        "Ham veri sayısı": len(pd.read_csv(veri_yolu, header=None)),
        "Temiz veri sayısı": len(veriler["temiz_veri"]),
        "Eğitim kayıt sayısı": len(y_train),
        "Eğitim sınıf 0": int((y_train == 0).sum()),
        "Eğitim sınıf 1": int((y_train == 1).sum()),
        "Test kayıt sayısı": len(y_test),
        "Test sınıf 0": int((y_test == 0).sum()),
        "Test sınıf 1": int((y_test == 1).sum()),
        "Toplam doğru tahmin": dogru,
        "Toplam yanlış tahmin": yanlis,
        "Gerçek 0 - Tahmin 0": sifir_sifir,
        "Gerçek 0 - Tahmin 1": sifir_bir,
        "Gerçek 1 - Tahmin 0": bir_sifir,
        "Gerçek 1 - Tahmin 1": bir_bir
    }

    test_ozeti = pd.DataFrame(
        ham_sonuclar.items(),
        columns=["bilgi", "deger"]
    )

    # Sonuçların tutarlılık kontrolleri
    assert dogru + yanlis == len(y_test)
    assert sifir_sifir + sifir_bir == int((y_test == 0).sum())
    assert bir_sifir + bir_bir == int((y_test == 1).sum())
    assert sifir_sifir + bir_bir == dogru
    assert sifir_bir + bir_sifir == yanlis
    assert test_tahminleri["kayit_indeksi"].is_unique

    return test_tahminleri, test_ozeti


def sonuclari_kaydet(test_tahminleri, test_ozeti, klasor):
    """Ham test sonuçlarını CSV dosyalarına kaydeder ve doğrular."""

    klasor = Path(klasor)
    klasor.mkdir(parents=True, exist_ok=True)

    tahmin_yolu = klasor / "test_tahminleri.csv"
    ozet_yolu = klasor / "test_ozeti.csv"

    test_tahminleri.to_csv(
        tahmin_yolu, index=False, encoding="utf-8-sig"
    )

    test_ozeti.to_csv(
        ozet_yolu, index=False, encoding="utf-8-sig"
    )

    pd.testing.assert_frame_equal(
        pd.read_csv(tahmin_yolu), test_tahminleri
    )

    pd.testing.assert_frame_equal(
        pd.read_csv(ozet_yolu), test_ozeti
    )

    return tahmin_yolu, ozet_yolu
