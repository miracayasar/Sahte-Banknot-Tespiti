import warnings
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from Preprocessing import veri_hazirla


def model_olustur():
    """Standart hiperparametrelerle Lojistik Regresyon modelini tanımlar."""
    return LogisticRegression(
        solver="lbfgs",
        max_iter=1000,
        C=1.0
    )


def lojistik_regresyon_egit(veri_yolu="data/data_banknote_authentication.txt"):
    """
    Ortak veri hazırlama modülünü kullanarak Lojistik Regresyon modelini
    ölçeklendirilmiş eğitim verisi ile eğitir ve doğrular.
    """
    veriler = veri_hazirla(veri_yolu)
    X_train_scaled = veriler["X_train_scaled"]
    y_train = veriler["y_train"]

    model = model_olustur()

    with warnings.catch_warnings(record=True) as uyarilar:
        warnings.simplefilter("always", ConvergenceWarning)
        model.fit(X_train_scaled, y_train)

    yakinsama_uyarisi = any(
        issubclass(u.category, ConvergenceWarning) for u in uyarilar
    )
    assert not yakinsama_uyarisi, "Model eğitiminde ConvergenceWarning oluştu."
    assert list(model.classes_) == [0, 1], "Öğrenilen sınıflar [0, 1] olmalıdır."

    ornek_tahminler = model.predict(X_train_scaled[:5])
    assert len(ornek_tahminler) == 5, "Örnek tahmin uzunluğu 5 olmalıdır."
    assert set(ornek_tahminler).issubset({0, 1}), "Tahminler yalnızca 0 veya 1 olmalıdır."

    egitim_ozeti = {
        "algoritma": "LogisticRegression",
        "solver": model.solver,
        "max_iter": model.max_iter,
        "C": model.C,
        "iterasyon_sayisi": int(model.n_iter_[0]),
        "siniflar": model.classes_.tolist(),
        "agirliklar": dict(zip(veriler["X_train"].columns, model.coef_[0])),
        "sabit_terim": float(model.intercept_[0]),
    }

    return model, veriler, egitim_ozeti


def tahmin_et(model, X_olcekli):
    """Eğitilmiş model ile ölçeklendirilmiş yeni örnekler için sınıf tahmini üretir."""
    return model.predict(X_olcekli)


if __name__ == "__main__":
    egitilmis_model, _, ozet = lojistik_regresyon_egit()
    print("Lojistik Regresyon eğitimi tamamlandı.")
    print("İterasyon sayısı:", ozet["iterasyon_sayisi"])
    print("Sabit terim:", round(ozet["sabit_terim"], 6))
    print(pd.Series(ozet["agirliklar"], name="Ağırlık"))