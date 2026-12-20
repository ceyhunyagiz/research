# Üretken Yapay Zekâ Araçlarında Hassas Veri Sızıntısı ve DLP Analizi

![Python](https://img.shields.io/badge/Python-3.10+-047857?style=flat-square&logo=python&logoColor=white)
![PyTest](https://img.shields.io/badge/Test-PyTest-065f46?style=flat-square&logo=pytest&logoColor=white)
![Colab](https://img.shields.io/badge/Analiz-Google_Colab-0f766e?style=flat-square&logo=googlecolab&logoColor=white)
![Tarih](https://img.shields.io/badge/Dönem-Aralık_2026-334155?style=flat-square)
![Durum](https://img.shields.io/badge/Durum-Aktif_Geliştirme-059669?style=flat-square)

Marmara Üniversitesi Teknik Bilimler MYO — Bilgisayar Programcılığı **Araştırma Yöntem ve Teknikleri** dönem projesi.

Bu çalışma, üretken yapay zekâ araçlarına gönderilen metin istemlerinde (prompt) yer alan hassas verilerin kural tabanlı (Regex) bir **DLP (Data Loss Prevention)** filtresi ile ne doğrulukla tespit edilip maskelenebildiğini tamamen **sentetik veri** üzerinde ölçmektedir.

> **Kapsam Notu:** Ders koşullu onayı ve etik ilkeler doğrultusunda gerçek kullanıcı verisi veya anket kullanılmamış; senaryo temelli sentetik prompt veri seti üzerinden ikincil/teknik analiz yürütülmüştür.

## Araştırma Sorusu ve Hipotezler

* **Soru:** Kural tabanlı (regex) bir ön işleme filtresi, sentetik istemlerdeki hassas verileri kategorilere göre ne doğrulukla tespit edip maskeler?
* **H1:** Yapısal formatı belirgin verilerde (e-posta, IBAN, API anahtarı) yakalama duyarlılığı (Recall) %90'ın üzerindedir.
* **H2:** Biçimi serbest veya gizlenmiş/kısmi yazılmış ifadelerde (boşluklu telefon, sözcüksel parola vb.) yanlış negatif (False Negative) oranı belirgin biçimde artar.

## Dizin Yapısı

```text
research/
├── data/               # Sentetik prompt veri seti (prompts_dataset.csv)
├── src/                # DLP filtreleme modülü ve veri üretici betikler
├── tests/              # PyTest otomatik test senaryoları
├── notebooks/          # Google Colab analiz defteri (.ipynb)
├── docs/
│   ├── uml/            # Use Case, Class ve Activity diyagramları
│   └── figures/        # Performans grafikleri ve test ekran görüntüleri
├── .gitignore
└── README.md
```

## Kurulum ve Çalıştırma

```bash
# 1. Sentetik veri setini üret (data/prompts_dataset.csv)
python src/generate_dataset.py

# 2. Birim ve senaryo testlerini çalıştır
pip install pytest
python -m pytest -v
```

## Bulgular ve Görseller

Sentetik veri seti (`n = 105`, 7 kategori × 15 örnek) üzerinde çalıştırılan kural tabanlı DLP filtresinin Google Colab sonuçları:

| Metrik | Değer |
| :--- | :---: |
| **Doğruluk (Accuracy)** | %90,48 |
| **Kesinlik (Precision)** | %100,00 |
| **Duyarlılık (Recall)** | %88,89 |
| **F1 Skoru** | %94,12 |

* **H1 doğrulandı:** Yapısal formatı belirgin kategorilerin tamamı %90 üzerinde tespit edildi (`email`: %100,0, `iban`: %93,3, `api_key`: %93,3).
* **H2 doğrulandı:** Toplam 10 yanlış negatifin tamamı düzensiz/serbest biçimli örneklerden ve ek almış anahtar kelimelerden (`şifresi`) kaynaklandı.

### Performans Grafikleri

<p align="center">
  <img src="docs/figures/category_detection_rate.png" width="54%" alt="Kategori Bazlı Tespit Oranı" />
  <img src="docs/figures/confusion_matrix.png" width="42%" alt="Karmaşıklık Matrisi" />
</p>

### Test Otomasyonu (PyTest)

<p align="center">
  <img src="docs/figures/pytest_results.png" width="85%" alt="PyTest Sonuçları" />
</p>

### UML Diyagramları

* [Use Case Diyagramı](docs/uml/use_case.png)
* [Class Diyagramı](docs/uml/class_diagram.png)
* [Activity Diyagramı](docs/uml/activity_diagram.png)

## Kullanılan Araçlar

* **Dil ve Analiz:** Python 3, Pandas, Matplotlib, Scikit-learn (Google Colab)
* **Test Otomasyonu:** PyTest
* **Modelleme:** UML (Use Case, Class, Activity)
* **Raporlama:** Overleaf (LaTeX — IEEE Conference şablonu)

## Geliştirici

**Ceyhun Yağız Yılmaz** — Bilgisayar Programcılığı, Marmara Üniversitesi  
[GitHub](https://github.com/ceyhunyagiz) · Aralık 2026