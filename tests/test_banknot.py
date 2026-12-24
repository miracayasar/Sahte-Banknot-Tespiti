"""Depo kökünden python -m pytest -v tests/test_banknot.py ile çalıştırın."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from Preprocessing import veri_hazirla
from LogisticRegressionModel import lojistik_regresyon_egit
from DecisionTreeModel import karar_agaci_egit
from ModelTesting import model_test_et, sonuclari_kaydet

DATA = ROOT / "data" / "data_banknote_authentication.txt"


@pytest.fixture(scope="module")
def dataset():
    return veri_hazirla(DATA)


def reject(tmp_path, content, message):
    file = tmp_path / "input.txt"
    file.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        veri_hazirla(file)


def test_01_sutun_sayisi(tmp_path):
    reject(tmp_path, "1,2,3,0", "beş sütun")


def test_02_eksik_deger(tmp_path):
    reject(tmp_path, "1,2,,4,0", "eksik değer")


def test_03_gecersiz_etiket(tmp_path):
    reject(tmp_path, "1,2,3,4,0\n2,3,4,5,1\n3,4,5,6,2", "0 ve 1")


def test_04_tekrar_ve_ayrim(dataset):
    clean = dataset["temiz_veri"]
    train, test = dataset["X_train"], dataset["X_test"]
    assert (len(clean), len(train), len(test)) == (1348, 1078, 270)
    assert not clean.duplicated().any()
    assert train.index.intersection(test.index).empty
    assert train.merge(test, how="inner").empty
    assert dataset["y_test"].value_counts().to_dict() == {0:148, 1:122}


def test_05_olcekleme(dataset):
    x = dataset["X_train"].to_numpy()
    z = (dataset["X_test"].to_numpy() - x.mean(axis=0)) / x.std(axis=0)
    np.testing.assert_allclose(dataset["X_test_scaled"], z, atol=1e-10, rtol=0)


def test_06_indeks_uyusmazligi(dataset):
    broken = dict(dataset, y_test=dataset["y_test"].iloc[::-1])
    with pytest.raises(ValueError, match="eşleşmiyor"):
        model_test_et(None, broken, DATA, olcekli=False)


@pytest.fixture(scope="module")
def logistic():
    model, d, _ = lojistik_regresyon_egit(DATA)
    return model_test_et(model, d, DATA, olcekli=True)


def check_outputs(pair, folder, errors):
    pred, summary = pair
    path = ROOT / "outputs" / "model_testi" / folder
    pd.testing.assert_frame_equal(pred, pd.read_csv(path / "test_tahminleri.csv"))
    pd.testing.assert_frame_equal(summary, pd.read_csv(path / "test_ozeti.csv"))
    wrong = pred[pred.gercek_sinif != pred.tahmin_edilen_sinif]
    assert sorted(wrong.kayit_indeksi) == errors
    assert (wrong.gercek_sinif == 0).all()
    print(f"{folder}: {len(pred)-len(wrong)}/{len(pred)} dogru, hata indeksleri: {errors}")


def test_07_lojistik_regresyon(logistic):
    check_outputs(logistic, "lojistik_regresyon", [4, 21, 107, 248])


def test_08_karar_agaci():
    model, d, stats = karar_agaci_egit(DATA)
    assert (model.get_depth(), model.get_n_leaves()) == (7, 19)
    assert round(stats["capraz_dogrulama_dogrulugu"], 4) == 0.9842
    check_outputs(model_test_et(model, d, DATA, olcekli=False), "karar_agaci", [])


def test_09_csv_kayit(logistic, tmp_path):
    paths = sonuclari_kaydet(*logistic, tmp_path)
    for path, expected in zip(paths, logistic):
        pd.testing.assert_frame_equal(pd.read_csv(path), expected)
