# AI-Supported Rocket Fin Aerodynamic Analysis and Design System  
## Roket Kanatçık Tasarımı için Yapay Zekâ Destekli Aerodinamik Tahmin Sistemi

Python tabanlı bu proje, **NACA 4-digit kanat profilleri**, **XFOIL analizi**, **roket stabilite hesapları** ve **makine öğrenmesi modellemesini** bir araya getirerek hızlı tasarım değerlendirmesi yapmayı amaçlamaktadır.

Bu çalışma, **TÜBİTAK 2209-A** kapsamında geliştirilmektedir.

**Proje Durumu:** Geliştirme aşamasında  
**Kapsam:** TÜBİTAK 2209-A  
**Erişim:** Ekip içi / akademik değerlendirme  

---

## ⚠️ Usage Terms and Restrictions (Kullanım Şartları ve Kısıtlamalar)

This project has been developed within the scope of **TÜBİTAK 2209-A Undergraduate Research Program** and is intended solely for **academic research, evaluation, and internal development purposes**.

The source code, algorithms, data generation pipelines, and all related materials in this repository are the intellectual property of the project authors.

### Allowed Usage
- Viewing and examining the code for academic evaluation (e.g., jury review)
- Internal collaboration between authorized project members
- Educational reference with explicit permission from the authors

### Strictly Prohibited
- Unauthorized copying, redistribution, or publication of the code
- Commercial use of any part of the project without written permission
- Reusing the algorithms, models, or data pipelines in other projects without attribution and approval
- Claiming this work (in whole or in part) as your own

### Violation Notice
Any unauthorized use, reproduction, or distribution of this project may result in academic and/or legal consequences under applicable intellectual property laws.

By accessing this repository, you agree to comply with these terms.

> Bu proje TÜBİTAK 2209-A kapsamında geliştirilmiştir. Kodlar yalnızca akademik inceleme ve ekip içi kullanım içindir. İzinsiz kullanım, paylaşım veya ticari kullanım yasaktır.

---

## Projenin Amacı

Bu proje, roket kanatçık tasarım sürecini hızlandırmak amacıyla geliştirilmiştir. Klasik yöntemde her yeni tasarım için yeniden ve maliyetli analizler yapılması gerekirken, bu sistem veri seti üretimi ve makine öğrenmesi yaklaşımı sayesinde yeni tasarımlar için hızlı ve verimli tahminler yapabilmektedir.

Bu kapsamda şu hedeflenmiştir:

- NACA 4-digit kanat profillerinin sayısal olarak üretilmesi  
- XFOIL ile bu profillerin aerodinamik katsayılarının elde edilmesi  
- Roket geometrisi ile birlikte kanatçık konfigürasyonlarının kararlılık açısından değerlendirilmesi  
- Tüm bu sonuçlardan bir eğitim veri seti oluşturulması  
- Veri seti ile makine öğrenmesi modeli eğitilmesi  
- Yeni bir kanat profili ve konfigürasyon için hızlı performans tahmini yapılması  

Bu sayede proje, hem **fizik tabanlı analiz** hem de **yapay zekâ tabanlı tahmin** yaklaşımını bir araya getirmektedir.

---

## Genel Çalışma Mantığı

Sistem aşağıdaki akışla çalışır:

1. NACA 4-digit kanat profilleri üretilir  
2. Her profil için geometri verisi oluşturulur  
3. Üretilen profiller XFOIL ile analiz edilir  
4. XFOIL’den `Cl`, `Cd`, `Cm` ve `Cl/Cd` gibi aerodinamik çıktılar alınır  
5. Bu çıktılar roket kanatçık konfigürasyonları ile birleştirilir  
6. Roket geometrisine göre stabilite ve performans hesapları yapılır  
7. Elde edilen tüm veriler bir veri setinde toplanır  
8. Bu veri seti ile makine öğrenmesi modeli eğitilir  
9. Eğitilen model, yeni bir tasarım için hızlı tahmin üretir  
10. Yapay zekâ tahmini ile XFOIL sonucu karşılaştırılarak model doğruluğu analiz edilir  

---

## Projede Kullanılan Temel Yaklaşım

Bu proje iki ana bölümden oluşur:

### 1. Fizik Tabanlı Bölüm
Bu bölümde doğrudan mühendislik hesapları ve aerodinamik analizler kullanılmaktadır:

- NACA profil geometrisi oluşturma  
- XFOIL ile profil analizi  
- Roket geometrisi tanımlama  
- Kanatçık konfigürasyonu değerlendirme  
- Stabilite ve performans hesapları  

### 2. Yapay Zekâ Tabanlı Bölüm
Bu bölümde fizik tabanlı analizlerden elde edilen veri ile model eğitilmektedir:

- Veri seti oluşturma ve temizleme  
- Regresyon modeli eğitimi  
- Model performansını değerlendirme  
- Yeni tasarımlar için hızlı tahmin üretme  

---

## Proje Klasör Yapısı

```text
rocket-fin-ai/
│
├── README.md
├── .gitignore
│
├── src/
│   ├── comparison/
│   │   ├── __init__.py
│   │   ├── compare_ai_vs_xfoil.py
│   │   └── run_demo_case.py
│   │
│   ├── data_generation/
│   │   └── generate_naca_dataset.py
│   │
│   ├── dataset/
│   │   └── build_full_dataset.py
│   │
│   ├── physics/
│   │   ├── rocket_geometry.py
│   │   ├── scoring.py
│   │   └── stability_calculator.py
│   │
│   ├── training/
│   │   ├── evaluate.py
│   │   ├── find_best_design.py
│   │   ├── plot_results.py
│   │   ├── predict.py
│   │   ├── predict_airfoil_metrics.py
│   │   ├── train.py
│   │   └── train_rocket_model.py
│   │
│   └── xfoil_analysis/
│       ├── run_single_xfoil.py
│       └── run_xfoil_dataset.py