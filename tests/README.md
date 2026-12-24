# Sahte Banknot Tespiti için yazılım testleri

Bu klasör, [Sahte Banknot Tespiti](https://github.com/miracayasar/Sahte-Banknot-Tespiti) projesinin `3d58aae` sürümündeki Python modüllerini ve kayıtlı CSV çıktılarını sınar. Klasörü proje köküne, `src` ve `outputs` ile aynı düzeye yerleştirin.

## Kurulum

1. [UCI Banknote Authentication](https://doi.org/10.24432/C55P57) veri kümesini indirin. Arşivdeki `data_banknote_authentication.txt` dosyasını proje kökünden itibaren `data/data_banknote_authentication.txt` yoluna koyun. Ham veri dosyasını GitHub'a eklemeyin.
2. Python 3.12 ile proje kökünde bir sanal ortam oluşturun. Windows PowerShell için aşağıdaki komutları kullanabilirsiniz.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tests/requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -v tests/test_banknot.py --html=pytest.html --self-contained-html
```

Google Colab veya etkin bir Python ortamında aşağıdaki komutları proje kökünde çalıştırabilirsiniz.

```bash
python -m pip install -r tests/requirements-test.txt
python -m pytest -v tests/test_banknot.py --html=pytest.html --self-contained-html
```

## Sonuçları okuma

T01–T03 hatalı girdilerin reddini, T04–T06 veri ayrımını, ölçeklemeyi ve etiket sırasını sınar. T07 ve T08 modelleri yeniden eğitir, her tahmini ve özet tabloyu depodaki sonuçlarla karşılaştırır. T09 geçici bir klasörde CSV yazma ve geri okuma işlemlerini sınar. Projedeki model dosyaları değiştirilmez.

Bu klasördeki `pytest.html`, makalede kullanılan 24 Aralık 2026 tarihli çalıştırmanın çıktısıdır. Kendi çalıştırmanızın raporu proje kökünde oluşur. Raporu tarayıcıda açıp T07 ve T08 satırlarını genişleterek model sonuçlarını görebilirsiniz. Geçen dokuz test uygulama kodunun bu senaryolardaki davranışını doğrular. Modelin her banknotu doğru tanıdığını göstermez.
