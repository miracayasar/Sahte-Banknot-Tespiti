import pandas as pd
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier, export_text
from Preprocessing import veri_hazirla


PARAMETRE_IZGARASI = {
    "criterion": ["gini", "entropy"],
    "max_depth": [2, 3, 4, 5, 6, 8, None],
    "min_samples_leaf": [1, 2, 5, 10],
}


def model_olustur(**parametreler):
    """Karar Ağacı modelini tanımlar. random_state sabit tutulur."""
    return DecisionTreeClassifier(random_state=42, **parametreler)


def karar_agaci_egit(veri_yolu="data/data_banknote_authentication.txt"):
    """
    Ortak veri hazırlama modülünü kullanarak Karar Ağacı modelini
    ölçeklendirilmemiş eğitim verisi ile eğitir ve doğrular.

    Hiperparametreler yalnızca eğitim kümesi içinde, 5 katlı çapraz
    doğrulama ile seçilir. Test kümesi bu aşamada kullanılmaz.
    """
    veriler = veri_hazirla(veri_yolu)
    X_train = veriler["X_train"]
    y_train = veriler["y_train"]

    arama = GridSearchCV(
        estimator=model_olustur(),
        param_grid=PARAMETRE_IZGARASI,
        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
        scoring="accuracy",
        n_jobs=1,
    )
    arama.fit(X_train, y_train)
    model = arama.best_estimator_

    assert list(model.classes_) == [0, 1], "Öğrenilen sınıflar [0, 1] olmalıdır."

    ornek_tahminler = model.predict(X_train.iloc[:5])
    assert len(ornek_tahminler) == 5, "Örnek tahmin uzunluğu 5 olmalıdır."
    assert set(ornek_tahminler).issubset({0, 1}), "Tahminler yalnızca 0 veya 1 olmalıdır."

    egitim_ozeti = {
        "algoritma": "DecisionTreeClassifier",
        "en_iyi_parametreler": arama.best_params_,
        "capraz_dogrulama_dogrulugu": float(arama.best_score_),
        "egitim_dogrulugu": float(model.score(X_train, y_train)),
        "agac_derinligi": int(model.get_depth()),
        "yaprak_sayisi": int(model.get_n_leaves()),
        "siniflar": model.classes_.tolist(),
        "ozellik_onemleri": dict(zip(X_train.columns, model.feature_importances_)),
        "kurallar": export_text(model, feature_names=list(X_train.columns)),
        "cv_sonuclari": pd.DataFrame(arama.cv_results_),
    }

    return model, veriler, egitim_ozeti


def tahmin_et(model, X):
    """Eğitilmiş model ile ölçeklendirilmemiş yeni örnekler için sınıf tahmini üretir."""
    return model.predict(X)


if __name__ == "__main__":
    egitilmis_model, _, ozet = karar_agaci_egit()
    print("Karar Ağacı eğitimi tamamlandı.")
    print("En iyi parametreler:", ozet["en_iyi_parametreler"])
    print("Çapraz doğrulama doğruluğu:", round(ozet["capraz_dogrulama_dogrulugu"], 4))
    print("Derinlik:", ozet["agac_derinligi"], "| Yaprak sayısı:", ozet["yaprak_sayisi"])
    print(pd.Series(ozet["ozellik_onemleri"], name="Önem"))
