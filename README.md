# 🚧 Zone Intrusion Detection with YOLOv8 + ByteTrack
## Detecção de Intrusão em Zona de Exclusão com YOLOv8 + ByteTrack

🌐 Language / Idioma
🇧🇷 Português - secoes marcadas com [PT]
🇺🇸 English - sections marked with [EN]

---

🇧🇷 [PT] Visão Geral do Projeto

Este repositório documenta o desenvolvimento de um sistema de detecção de intrusão em zonas de exclusão para monitoramento de segurança industrial, combinando detecção de pessoas com rastreamento multi-objeto em tempo real.

Contexto

Em ambientes críticos como canteiros de obra, mineração e instalações de oleo e gas, certas areas representam risco elevado e devem ser restritas a pessoal nao autorizado. A deteccao tardia de uma intrusao pode resultar em acidentes graves, danos a equipamentos e perdas humanas.

A solucao proposta utiliza um modelo YOLOv8n pre-treinado (COCO) combinado com o algoritmo de rastreamento ByteTrack, adicionando uma camada de logica geometrica (teste ponto-em-poligono) para detectar quando uma pessoa entra em uma zona proibida predefinida.

O que foi feito

- Selecao e exploracao de dataset de videos reais de canteiro de obra (Construction Activity Recognition Dataset)
- Pipeline completo de inferencia com YOLOv8n + ByteTrack (sem fine-tuning necessario)
- Logica de zona de exclusao via poligono configuravel (point-in-polygon com OpenCV)
- Geracao de video anotado com alertas visuais em tempo real
- Log de intrusoes por ID de pessoa rastreada (tempo e duracao dentro da zona)
- Testes unitarios para as funcoes de geometria e logica de intrusao
- Video de output publicado no Hugging Face Hub

🇺🇸 [EN] Project Overview

This repository documents the development of an exclusion zone intrusion detection system for industrial safety monitoring, combining person detection with real-time multi-object tracking.

Context

In critical environments such as construction sites, mining, and oil and gas facilities, certain areas represent high risk and must be restricted to unauthorized personnel. Late detection of an intrusion can result in serious accidents, equipment damage, and loss of life.

The proposed solution uses a pretrained YOLOv8n model (COCO) combined with the ByteTrack tracking algorithm, adding a geometric logic layer (point-in-polygon test) to detect when a person enters a predefined forbidden zone.

What was done

- Selection and exploration of a real construction site video dataset (Construction Activity Recognition Dataset)
- Complete inference pipeline with YOLOv8n + ByteTrack (no fine-tuning required)
- Configurable exclusion zone logic via polygon (point-in-polygon with OpenCV)
- Annotated output video generation with real-time visual alerts
- Intrusion log per tracked person ID (time and duration inside the zone)
- Unit tests for geometry and intrusion logic functions
- Output video published to Hugging Face Hub

---

📊 Results at a Glance / Resultados em Resumo

| Metric / Metrica | Value / Valor |
|---|---|
| Video duration / Duracao do video | 72.9 seconds / segundos |
| Total frames processed / Frames processados | 2.184 |
| Unique intruders detected / Intrusos unicos detectados | 5 |
| Total intrusion frames / Frames com intrusao | 254 |
| Intrusion rate / Taxa de intrusao | 11.6% |
| Longest intrusion / Maior intrusao | Person ID 35 - 7.3 seconds / segundos |

🇧🇷 [PT] Anotacoes visuais no video de output:
- Caixa **vermelha** - pessoa dentro da zona de exclusao (alerta ativo)
- Caixa **azul** - pessoa fora da zona (seguro)
- Poligono **verde** - zona de exclusao configurada
- **Rastro** - historico de movimento de cada pessoa rastreada

🇺🇸 [EN] Visual annotations in the output video:
- **Red** bounding box - person inside exclusion zone (alert active)
- **Blue** bounding box - person outside zone (safe)
- **Green** polygon - configured exclusion zone
- **Trail** - movement history of each tracked person

---

🗂️ Repository Structure / Estrutura do Repositorio

```
zone-intrusion-detection-bytetrack/
│
├── README.md
├── requirements.txt
│
├── notebooks/
│   └── zone-intrusion-detection-bytetrack.ipynb   - full pipeline / pipeline completo
│
├── src/
│   ├── __init__.py
│   └── utils.py        - geometry, drawing & intrusion logic / geometria, desenho e logica de intrusao
│
├── tests/
│   ├── __init__.py
│   └── test_utils.py   - unit tests / testes unitarios
│
└── Hugging Face: marco1988/zone-intrusion-detection-bytetrack
    └── output_tracking.mp4   - annotated output video / video anotado
```

---

📦 Dataset

🇧🇷 [PT] Detalhes do Dataset

- **Nome:** Construction Activity Recognition Dataset
- **Fonte:** Kaggle - by Ehsaan Ali
- **Total de videos:** 85 arquivos MP4
- **Categorias:** brickmasonry, carpenting, concreting, excavation, plumbing, welding
- **Video usado:** brickmasonry 13.mp4 (72.9s, 30 FPS, 568x320)
- **Licenca:** CC0 - Public Domain

🇺🇸 [EN] Dataset Details

- **Name:** Construction Activity Recognition Dataset
- **Source:** Kaggle - by Ehsaan Ali
- **Total videos:** 85 MP4 files
- **Categories:** brickmasonry, carpenting, concreting, excavation, plumbing, welding
- **Video used:** brickmasonry 13.mp4 (72.9s, 30 FPS, 568x320)
- **License:** CC0 - Public Domain

---

🏋️ Pipeline Configuration / Configuracao do Pipeline

| Parameter / Parametro | Value / Valor |
|---|---|
| Detection model / Modelo de deteccao | YOLOv8n (COCO pretrained) |
| Tracker / Rastreador | ByteTrack (integrated in Ultralytics) |
| Detected class / Classe detectada | person (COCO class 0) |
| Confidence threshold / Limiar de confianca | 0.3 |
| IoU threshold | 0.5 |
| Zone type / Tipo de zona | Rectangular polygon / Poligono retangular |
| Platform / Plataforma | Kaggle Notebooks (Tesla T4) |

---

🔬 Key Design Decision / Decisao de Design Principal

🇧🇷 [PT] Este projeto usa intencionalmente o YOLOv8n **sem fine-tuning**. O modelo pre-treinado no COCO ja alcanca mAP50 acima de 90% para a classe `person`, tornando o fine-tuning desnecessario para esse caso de uso. A contribuicao tecnica do projeto esta na **camada de tracking + logica geometrica de intrusao** construida sobre a deteccao base, o que o diferencia claramente do Projeto 1 (deteccao de EPI com fine-tuning customizado).

🇺🇸 [EN] This project intentionally uses YOLOv8n **without fine-tuning**. The COCO pretrained model already achieves mAP50 above 90% for the `person` class, making fine-tuning unnecessary for this use case. The technical contribution lies in the **tracking + geometric intrusion logic layer** built on top of base detection, which clearly differentiates it from Project 1 (PPE detection with custom fine-tuning).

---

🚀 Quick Start / Inicio Rapido

🇧🇷 [PT]

```bash
pip install -r requirements.txt
```

```python
from src.utils import is_inside_zone, draw_zone, build_intrusion_summary
import numpy as np

# Define exclusion zone
zone = np.array([[350, 80], [560, 80], [560, 320], [350, 320]], dtype=np.int32)

# Check if a person center is inside
intruding = is_inside_zone(cx=450, cy=200, zone_polygon=zone)
print(f"Intruding: {intruding}")
```

🇺🇸 [EN]

```bash
pip install -r requirements.txt
```

```python
from src.utils import is_inside_zone, draw_zone, build_intrusion_summary
import numpy as np

# Define exclusion zone
zone = np.array([[350, 80], [560, 80], [560, 320], [350, 320]], dtype=np.int32)

# Check if a person center is inside
intruding = is_inside_zone(cx=450, cy=200, zone_polygon=zone)
print(f"Intruding: {intruding}")
```

---

🧪 Running Tests / Rodando os Testes

```bash
pytest tests/ -v
```

🇧🇷 [PT] Os testes cobrem a logica de ponto-em-poligono, geracao de resumo de intrusoes e casos de borda (ponto na borda, log vazio). Rodam sem GPU ou arquivos de video.

🇺🇸 [EN] Tests cover point-in-polygon logic, intrusion summary generation, and edge cases (point on border, empty log). They run without GPU or video files.

---

🗺️ Possible Improvements / Possiveis Melhorias

🇧🇷 [PT]
- Suporte a multiplas zonas de exclusao simultaneas com diferentes niveis de restricao
- Interface grafica para definicao interativa das zonas por camera
- Filtragem temporal (N frames consecutivos) para evitar falsos positivos em passagens rapidas
- Integracao com sistema de alertas (webhook, email, dashboard)
- Adicionar pipeline de CI/CD com GitHub Actions para rodar os testes automaticamente

🇺🇸 [EN]
- Support for multiple simultaneous exclusion zones with different restriction levels
- Graphical interface for interactive zone definition per camera
- Temporal filtering (N consecutive frames) to avoid false positives on quick crossings
- Integration with alert systems (webhook, email, dashboard)
- Add CI/CD pipeline with GitHub Actions to run tests automatically

---

📎 Resources / Recursos

| Resource / Recurso | Link |
|---|---|
| 🤗 Output video (Hugging Face) | marco1988/zone-intrusion-detection-bytetrack |
| 📦 Dataset (Kaggle) | Construction Activity Recognition Dataset - Ehsaan Ali |
| 📓 Notebook | notebooks/zone-intrusion-detection-bytetrack.ipynb |
| 🏗️ Framework | Ultralytics YOLOv8 + ByteTrack |
| 🔗 Project 1 | MarcoCostaSilva/ppe-detection-yolov8-training |

---

👤 Author / Autor

Marco Aurelio Costa da Silva
