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
└── README.md