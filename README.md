<h1 align="center">Zone Intrusion Detection with YOLOv8 + ByteTrack<br>Detecção de Intrusão em Zona de Exclusão com YOLOv8 + ByteTrack</h1>

<p align="center">
  <a href="https://www.python.org/"><img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white"></a>
  <a href="https://docs.ultralytics.com/"><img alt="Ultralytics YOLOv8" src="https://img.shields.io/badge/Ultralytics-YOLOv8n-111F68?style=flat"></a>
  <a href="https://github.com/ifzhang/ByteTrack"><img alt="ByteTrack" src="https://img.shields.io/badge/ByteTrack-tracking-0ea5e9?style=flat"></a>
  <a href="https://pytorch.org/"><img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white"></a>
  <a href="https://opencv.org/"><img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat&logo=opencv&logoColor=white"></a>
  <a href="https://numpy.org/"><img alt="NumPy" src="https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white"></a>
  <a href="https://matplotlib.org/"><img alt="Matplotlib" src="https://img.shields.io/badge/Matplotlib-11557C?style=flat"></a>
  <a href="https://jupyter.org/"><img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-F37626?style=flat&logo=jupyter&logoColor=white"></a>
  <a href="https://www.kaggle.com/"><img alt="Kaggle" src="https://img.shields.io/badge/Kaggle-T4%20GPU-20BEFF?style=flat&logo=kaggle&logoColor=white"></a>
  <a href="https://huggingface.co/marco1988/zone-intrusion-detection-bytetrack"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-v%C3%ADdeo%20de%20sa%C3%ADda-FFD21E?style=flat&logo=huggingface&logoColor=black"></a>
  <a href="https://docs.pytest.org/"><img alt="pytest" src="https://img.shields.io/badge/pytest-8%20testes-0A9EDC?style=flat&logo=pytest&logoColor=white"></a>
  <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white">
  <img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white">
</p>

<p align="center"><a href="#português-pt-br">Português</a> | <a href="#english">English</a></p>

<p align="center">
  <img src="docs/images/frames_saida.png" width="100%" alt="Seis frames do vídeo de saída com zona de exclusão em verde, pessoas rastreadas com ID e alerta em vermelho">
</p>

---

## Português (PT-BR)

Detecção de intrusão em zona de exclusão para monitoramento de segurança industrial: o **YOLOv8n** detecta pessoas, o **ByteTrack** atribui um ID a cada uma ao longo do vídeo e um teste **ponto em polígono** (OpenCV) indica quando alguém entra na área proibida.

### Sumário

- [Visão geral](#visão-geral)
- [Pipeline](#pipeline)
- [Resultados](#resultados)
- [Dataset](#dataset)
- [Configuração](#configuração)
- [Decisão de projeto](#decisão-de-projeto)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Como usar](#como-usar)
- [Testes](#testes)
- [Limitações e melhorias futuras](#limitações-e-melhorias-futuras)
- [Recursos](#recursos)
- [Autor](#autor)
- [Contato](#contato)

### Visão geral

Em ambientes críticos, como canteiros de obra, mineração e instalações de óleo e gás, certas áreas representam risco elevado e devem ser restritas a pessoal não autorizado. A detecção tardia de uma intrusão pode resultar em acidentes graves, danos a equipamentos e perdas humanas.

O projeto combina um **YOLOv8n pré-treinado no COCO** com o **ByteTrack** e uma camada de lógica geométrica que verifica se o centro da caixa de cada pessoa rastreada está dentro de um polígono definido.

O que o projeto entrega:

- Exploração do dataset de vídeos reais de canteiro de obra e escolha de um vídeo para o teste.
- Pipeline de inferência com YOLOv8n e ByteTrack, **sem fine-tuning**.
- Zona de exclusão configurável por polígono, com teste ponto em polígono do OpenCV.
- Vídeo anotado com a zona, caixas por cor, ID, rastro de movimento e contador de frames.
- Log de intrusões por ID rastreado (frames e duração em segundos dentro da zona).
- Testes unitários da geometria e do resumo de intrusões, que rodam sem GPU nem vídeo.
- Vídeo de saída publicado no Hugging Face Hub.

### Pipeline

<p align="center">
  <img src="docs/images/pipeline_pt.png" width="100%" alt="Pipeline: vídeo, YOLOv8n, ByteTrack, centro da caixa, ponto em polígono, vídeo anotado e log por ID">
</p>

1. O vídeo é lido quadro a quadro com o OpenCV.
2. O YOLOv8n detecta apenas a classe `person` (classe 0 do COCO).
3. O ByteTrack, integrado ao Ultralytics, mantém um ID para cada pessoa entre os quadros.
4. O centro da caixa de cada pessoa é testado contra o polígono da zona com `cv2.pointPolygonTest` (ponto na borda conta como dentro).
5. Quem está dentro é marcado em vermelho e registrado no log de intrusões, e o quadro anotado é gravado no vídeo de saída.

### Resultados

Resultados no vídeo `brickmasonry 13.mp4`, com a zona retangular do notebook:

| Métrica | Valor |
|---|---|
| Duração do vídeo | 72,9 s (30 FPS, 568×320) |
| Frames processados | 2.184 |
| IDs de rastreamento com intrusão | 5 |
| Frames com intrusão | 254 |
| Taxa de intrusão | 11,6% dos frames |
| Maior intrusão | ID 35, 219 frames (7,3 s) |

<p align="center">
  <img src="docs/images/intrusoes_pt.png" width="85%" alt="Frames dentro da zona por ID rastreado: ID 35 com 219 frames, ID 25 com 23, ID 28 com 7, ID 26 com 4 e ID 34 com 1">
</p>

Um ID não equivale necessariamente a uma pessoa distinta: o rastreador pode trocar ou fragmentar IDs quando a pessoa sai de quadro ou fica parcialmente oculta. Os IDs 25, 26, 28 e 34, com entre 1 e 23 frames de intrusão, são trechos curtos que podem ser fragmentos de rastreamento.

**Anotações no vídeo de saída**

- Caixa **vermelha**: pessoa dentro da zona de exclusão (alerta ativo).
- Caixa **azul**: pessoa fora da zona.
- Polígono **verde**: zona de exclusão configurada.
- **Rastro**: histórico de movimento (últimos 30 pontos) de cada pessoa rastreada.

### Dataset

| Item | Detalhe |
|---|---|
| Nome | Construction Activity Recognition Dataset |
| Fonte | [Kaggle](https://www.kaggle.com/datasets/ehsaanali/construction-activity-recognition-dataset), de Ehsaan Ali |
| Conteúdo | 85 vídeos MP4 de canteiros de obra (cerca de 83 MB) |
| Categorias | brickmasonry, carpenting, concreting, excavation, plumbing, welding |
| Vídeo usado | `brickmasonry 13.mp4` (72,9 s, 30 FPS, 568×320) |
| Licença | CC0, domínio público (conforme informado na página do dataset) |

O vídeo escolhido mostra operários em primeiro plano, o que o torna útil para testar detecção de pessoas e a lógica de zona. A zona de exclusão (retângulo `[[350,80],[560,80],[560,320],[350,320]]`, na parte direita do quadro) foi desenhada manualmente para **simular** uma área restrita: não há uma área proibida real nessa filmagem.

<p align="center">
  <img src="docs/images/zona_exclusao.png" width="60%" alt="Frame do vídeo com a zona de exclusão em verde sobre a parede à direita">
</p>

### Configuração

| Parâmetro | Valor |
|---|---|
| Modelo de detecção | YOLOv8n (pré-treinado no COCO) |
| Rastreador | ByteTrack (`bytetrack.yaml`, integrado ao Ultralytics) |
| Classe detectada | `person` (COCO, classe 0) |
| Limiar de confiança | 0,3 |
| Limiar de IoU | 0,5 |
| Ponto testado | Centro da caixa delimitadora |
| Tipo de zona | Polígono retangular |
| Plataforma | Kaggle Notebooks (GPU Tesla T4) |

### Decisão de projeto

O projeto usa o YOLOv8n **sem fine-tuning**, de propósito: `person` é uma das classes do COCO, então o modelo pré-treinado já a detecta e o esforço vai para o que o modelo não faz sozinho, a **camada de rastreamento e a lógica geométrica de intrusão**. Isso o diferencia do [projeto de detecção de EPI](https://github.com/MarcoCostaSilva/ppe-detection-yolov8-training), que treina um modelo customizado. A qualidade da detecção e do rastreamento neste vídeo não foi medida contra anotações (veja as limitações).

### Estrutura do repositório

```
zone-intrusion-detection-bytetrack/
├── notebooks/
│   └── zone-intrusion-detection-bytetrack.ipynb   Pipeline completo (exploração, zona, tracking, resumo, exportação)
├── src/
│   ├── __init__.py
│   └── utils.py                                   Geometria, desenho e resumo de intrusões
├── tests/
│   ├── __init__.py
│   └── test_utils.py                              Testes unitários (8)
├── docs/
│   └── images/                                    Figuras usadas neste README
├── requirements.txt
└── README.md
```

O vídeo de saída (`output_tracking.mp4`) está no Hugging Face Hub: [`marco1988/zone-intrusion-detection-bytetrack`](https://huggingface.co/marco1988/zone-intrusion-detection-bytetrack).

As funções de `src/utils.py` (`is_inside_zone`, `draw_zone`, `draw_tracked_person`, `build_intrusion_summary`) reúnem a lógica que no notebook aparece inline.

### Como usar

```bash
git clone https://github.com/MarcoCostaSilva/zone-intrusion-detection-bytetrack.git
cd zone-intrusion-detection-bytetrack

python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\Activate.ps1     # Windows PowerShell

pip install -r requirements.txt
```

**Teste rápido da geometria** (não precisa de GPU nem de vídeo):

```python
import numpy as np
from src.utils import is_inside_zone

zone = np.array([[350, 80], [560, 80], [560, 320], [350, 320]], dtype=np.int32)
print(is_inside_zone(cx=450, cy=200, zone_polygon=zone))   # True
```

**Processar um vídeo** (usa os pesos `yolov8n.pt`, baixados automaticamente pelo Ultralytics na primeira execução):

```python
from collections import defaultdict

import cv2
import numpy as np
from ultralytics import YOLO

from src.utils import build_intrusion_summary, draw_tracked_person, draw_zone, is_inside_zone

VIDEO = "video.mp4"
ZONE = np.array([[350, 80], [560, 80], [560, 320], [350, 320]], dtype=np.int32)

model = YOLO("yolov8n.pt")                     # YOLOv8n pré-treinado no COCO
cap = cv2.VideoCapture(VIDEO)
fps = cap.get(cv2.CAP_PROP_FPS)
w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
out = cv2.VideoWriter("output_tracking.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))

trails = defaultdict(list)                     # id -> histórico de centros
intrusion_log = defaultdict(list)              # id -> frames dentro da zona
frame_idx = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    result = model.track(frame, persist=True, classes=[0], conf=0.3, iou=0.5,
                         tracker="bytetrack.yaml", verbose=False)[0]
    frame = draw_zone(frame, ZONE)

    if result.boxes is not None and result.boxes.id is not None:
        boxes = result.boxes.xyxy.cpu().numpy().astype(int)
        ids = result.boxes.id.cpu().numpy().astype(int)
        confs = result.boxes.conf.cpu().numpy()
        for (x1, y1, x2, y2), tid, conf in zip(boxes, ids, confs):
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            intruding = is_inside_zone(cx, cy, ZONE)
            trails[tid] = (trails[tid] + [(cx, cy)])[-30:]
            frame = draw_tracked_person(frame, (x1, y1, x2, y2), tid, conf,
                                        intruding, trails[tid])
            if intruding:
                intrusion_log[tid].append(frame_idx)

    out.write(frame)
    frame_idx += 1

cap.release()
out.release()
print(build_intrusion_summary(intrusion_log, frame_idx, fps))
```

Ajuste `ZONE` às coordenadas em pixels do seu vídeo. Para reproduzir o experimento original, abra o notebook no Kaggle com GPU, aponte `VIDEO_PATH` para o dataset e use a mesma zona. A última célula, que publica o vídeo no Hugging Face, exige um segredo `HF_TOKEN` e é opcional.

### Testes

```bash
pytest tests/ -v
```

São 8 testes: ponto dentro, fora, na borda e no vértice da zona, contagem de intrusos e frames, taxa de intrusão, duração em segundos e log vazio. Rodam em CPU, em segundos, sem vídeo nem modelo.

### Limitações e melhorias futuras

**Limitações**

- Os resultados vêm de **um único vídeo** curto e de baixa resolução (568×320), com a zona definida manualmente. O projeto demonstra o pipeline, não mede o desempenho em campo.
- Não há avaliação quantitativa da detecção nem do rastreamento (sem anotações de referência), então não há métricas como precisão, recall ou trocas de ID.
- A contagem de "intrusos únicos" é de **IDs do rastreador**, que podem fragmentar uma mesma pessoa.
- O teste usa o **centro da caixa**. Em câmeras com perspectiva, o ponto dos pés seria uma referência mais fiel da posição da pessoa no chão.
- Qualquer quadro em que a pessoa está dentro conta como intrusão, sem filtro temporal, então passagens rápidas geram alertas.
- O processamento foi feito em lote no Kaggle. Não foi medida a latência para uso em tempo real.

**Melhorias futuras**

- Múltiplas zonas simultâneas, com níveis diferentes de restrição.
- Interface gráfica para definir a zona por câmera.
- Filtragem temporal (N quadros consecutivos) para reduzir falsos positivos em passagens rápidas.
- Integração com alertas (webhook, e-mail, painel).
- Pipeline de CI com GitHub Actions para rodar os testes automaticamente.
- Avaliação com vídeos anotados e uso do ponto dos pés no teste da zona.

### Recursos

| Recurso | Link |
|---|---|
| Vídeo de saída (Hugging Face) | [marco1988/zone-intrusion-detection-bytetrack](https://huggingface.co/marco1988/zone-intrusion-detection-bytetrack) |
| Dataset (Kaggle) | [Construction Activity Recognition Dataset, Ehsaan Ali](https://www.kaggle.com/datasets/ehsaanali/construction-activity-recognition-dataset) |
| Notebook | [`notebooks/zone-intrusion-detection-bytetrack.ipynb`](notebooks/zone-intrusion-detection-bytetrack.ipynb) |
| Framework | [Ultralytics YOLOv8](https://docs.ultralytics.com/) e [ByteTrack](https://github.com/ifzhang/ByteTrack) |
| Projeto relacionado | [ppe-detection-yolov8-training](https://github.com/MarcoCostaSilva/ppe-detection-yolov8-training) |
| Projeto relacionado | [flood-area-segmentation-unet](https://github.com/MarcoCostaSilva/flood-area-segmentation-unet) |

### Autor

Marco Aurélio Costa da Silva.

### Contato

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/marco-costadasilva)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat&logo=gmail&logoColor=white)](mailto:marco.dev.data@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/MarcoCostaSilva)
[![Lattes](https://img.shields.io/badge/Lattes-CNPq-blue?style=flat)](https://lattes.cnpq.br/8887305754672433)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-050D1A?style=flat&logo=githubpages&logoColor=00C8FF)](https://marcocostasilva.github.io)

<p align="right"><a href="#português-pt-br">↑ Voltar ao topo</a></p>

---

## English

Exclusion zone intrusion detection for industrial safety monitoring: **YOLOv8n** detects people, **ByteTrack** assigns an ID to each one across the video, and a **point-in-polygon** test (OpenCV) flags when someone enters the forbidden area.

### Table of contents

- [Overview](#overview)
- [Pipeline](#pipeline-1)
- [Results](#results)
- [Dataset](#dataset-1)
- [Configuration](#configuration)
- [Design decision](#design-decision)
- [Repository structure](#repository-structure)
- [Usage](#usage)
- [Tests](#tests)
- [Limitations and future work](#limitations-and-future-work)
- [Resources](#resources)
- [Author](#author)
- [Contact](#contact)

### Overview

In critical environments, such as construction sites, mining and oil and gas facilities, some areas represent high risk and must be restricted to unauthorized personnel. Late detection of an intrusion can result in serious accidents, equipment damage and loss of life.

The project combines a **YOLOv8n pretrained on COCO** with **ByteTrack** and a geometric logic layer that checks whether the box center of each tracked person is inside a defined polygon.

What the project delivers:

- Exploration of a real construction site video dataset and selection of one video for the test.
- Inference pipeline with YOLOv8n and ByteTrack, **with no fine-tuning**.
- Configurable exclusion zone as a polygon, using OpenCV's point-in-polygon test.
- Annotated video with the zone, color-coded boxes, ID, movement trail and frame counter.
- Intrusion log per tracked ID (frames and duration in seconds inside the zone).
- Unit tests for the geometry and the intrusion summary, running without a GPU or video.
- Output video published to the Hugging Face Hub.

### Pipeline

<p align="center">
  <img src="docs/images/pipeline_en.png" width="100%" alt="Pipeline: video, YOLOv8n, ByteTrack, box center, point in polygon, annotated video and per-ID log">
</p>

1. The video is read frame by frame with OpenCV.
2. YOLOv8n detects only the `person` class (COCO class 0).
3. ByteTrack, integrated in Ultralytics, keeps an ID for each person across frames.
4. The box center of each person is tested against the zone polygon with `cv2.pointPolygonTest` (a point on the border counts as inside).
5. Anyone inside is marked in red and added to the intrusion log, and the annotated frame is written to the output video.

### Results

Results on the video `brickmasonry 13.mp4`, with the notebook's rectangular zone:

| Metric | Value |
|---|---|
| Video duration | 72.9 s (30 FPS, 568×320) |
| Frames processed | 2,184 |
| Tracking IDs with intrusion | 5 |
| Intrusion frames | 254 |
| Intrusion rate | 11.6% of frames |
| Longest intrusion | ID 35, 219 frames (7.3 s) |

<p align="center">
  <img src="docs/images/intrusoes_en.png" width="85%" alt="Frames inside the zone per tracked ID: ID 35 with 219 frames, ID 25 with 23, ID 28 with 7, ID 26 with 4 and ID 34 with 1">
</p>

An ID does not necessarily equal a distinct person: the tracker can swap or fragment IDs when a person leaves the frame or is partly occluded. IDs 25, 26, 28 and 34, with 1 to 23 intrusion frames, are short segments that may be tracking fragments.

**Annotations in the output video**

- **Red** box: person inside the exclusion zone (alert active).
- **Blue** box: person outside the zone.
- **Green** polygon: configured exclusion zone.
- **Trail**: movement history (last 30 points) of each tracked person.

### Dataset

| Item | Detail |
|---|---|
| Name | Construction Activity Recognition Dataset |
| Source | [Kaggle](https://www.kaggle.com/datasets/ehsaanali/construction-activity-recognition-dataset), by Ehsaan Ali |
| Content | 85 MP4 construction site videos (about 83 MB) |
| Categories | brickmasonry, carpenting, concreting, excavation, plumbing, welding |
| Video used | `brickmasonry 13.mp4` (72.9 s, 30 FPS, 568×320) |
| License | CC0, public domain (as stated on the dataset page) |

The chosen video shows workers in the foreground, which makes it useful to test person detection and the zone logic. The exclusion zone (rectangle `[[350,80],[560,80],[560,320],[350,320]]`, on the right side of the frame) was drawn by hand to **simulate** a restricted area: there is no real forbidden area in this footage.

<p align="center">
  <img src="docs/images/zona_exclusao.png" width="60%" alt="Video frame with the exclusion zone in green over the wall on the right">
</p>

### Configuration

| Parameter | Value |
|---|---|
| Detection model | YOLOv8n (COCO pretrained) |
| Tracker | ByteTrack (`bytetrack.yaml`, integrated in Ultralytics) |
| Detected class | `person` (COCO, class 0) |
| Confidence threshold | 0.3 |
| IoU threshold | 0.5 |
| Tested point | Bounding box center |
| Zone type | Rectangular polygon |
| Platform | Kaggle Notebooks (Tesla T4 GPU) |

### Design decision

The project uses YOLOv8n **without fine-tuning**, on purpose: `person` is one of the COCO classes, so the pretrained model already detects it and the effort goes into what the model does not do on its own, the **tracking layer and the geometric intrusion logic**. This sets it apart from the [PPE detection project](https://github.com/MarcoCostaSilva/ppe-detection-yolov8-training), which trains a custom model. Detection and tracking quality on this video was not measured against annotations (see the limitations).

### Repository structure

```
zone-intrusion-detection-bytetrack/
├── notebooks/
│   └── zone-intrusion-detection-bytetrack.ipynb   Full pipeline (exploration, zone, tracking, summary, export)
├── src/
│   ├── __init__.py
│   └── utils.py                                   Geometry, drawing and intrusion summary
├── tests/
│   ├── __init__.py
│   └── test_utils.py                              Unit tests (8)
├── docs/
│   └── images/                                    Figures used in this README
├── requirements.txt
└── README.md
```

The output video (`output_tracking.mp4`) is on the Hugging Face Hub: [`marco1988/zone-intrusion-detection-bytetrack`](https://huggingface.co/marco1988/zone-intrusion-detection-bytetrack).

The functions in `src/utils.py` (`is_inside_zone`, `draw_zone`, `draw_tracked_person`, `build_intrusion_summary`) gather logic that appears inline in the notebook.

### Usage

```bash
git clone https://github.com/MarcoCostaSilva/zone-intrusion-detection-bytetrack.git
cd zone-intrusion-detection-bytetrack

python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\Activate.ps1     # Windows PowerShell

pip install -r requirements.txt
```

**Quick geometry check** (no GPU or video needed):

```python
import numpy as np
from src.utils import is_inside_zone

zone = np.array([[350, 80], [560, 80], [560, 320], [350, 320]], dtype=np.int32)
print(is_inside_zone(cx=450, cy=200, zone_polygon=zone))   # True
```

**Process a video** (uses the `yolov8n.pt` weights, downloaded automatically by Ultralytics on first run):

```python
from collections import defaultdict

import cv2
import numpy as np
from ultralytics import YOLO

from src.utils import build_intrusion_summary, draw_tracked_person, draw_zone, is_inside_zone

VIDEO = "video.mp4"
ZONE = np.array([[350, 80], [560, 80], [560, 320], [350, 320]], dtype=np.int32)

model = YOLO("yolov8n.pt")                     # YOLOv8n pretrained on COCO
cap = cv2.VideoCapture(VIDEO)
fps = cap.get(cv2.CAP_PROP_FPS)
w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
out = cv2.VideoWriter("output_tracking.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))

trails = defaultdict(list)                     # id -> history of centers
intrusion_log = defaultdict(list)              # id -> frames inside the zone
frame_idx = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break

    result = model.track(frame, persist=True, classes=[0], conf=0.3, iou=0.5,
                         tracker="bytetrack.yaml", verbose=False)[0]
    frame = draw_zone(frame, ZONE)

    if result.boxes is not None and result.boxes.id is not None:
        boxes = result.boxes.xyxy.cpu().numpy().astype(int)
        ids = result.boxes.id.cpu().numpy().astype(int)
        confs = result.boxes.conf.cpu().numpy()
        for (x1, y1, x2, y2), tid, conf in zip(boxes, ids, confs):
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            intruding = is_inside_zone(cx, cy, ZONE)
            trails[tid] = (trails[tid] + [(cx, cy)])[-30:]
            frame = draw_tracked_person(frame, (x1, y1, x2, y2), tid, conf,
                                        intruding, trails[tid])
            if intruding:
                intrusion_log[tid].append(frame_idx)

    out.write(frame)
    frame_idx += 1

cap.release()
out.release()
print(build_intrusion_summary(intrusion_log, frame_idx, fps))
```

Adjust `ZONE` to your video's pixel coordinates. To reproduce the original experiment, open the notebook on Kaggle with a GPU, point `VIDEO_PATH` to the dataset and use the same zone. The last cell, which publishes the video to Hugging Face, requires an `HF_TOKEN` secret and is optional.

### Tests

```bash
pytest tests/ -v
```

There are 8 tests: point inside, outside, on the border and on the corner of the zone, count of intruders and frames, intrusion rate, duration in seconds and empty log. They run on CPU, in seconds, with no video or model.

### Limitations and future work

**Limitations**

- Results come from **a single** short, low-resolution video (568×320), with a manually defined zone. The project demonstrates the pipeline and does not measure field performance.
- There is no quantitative evaluation of detection or tracking (no ground-truth annotations), so there are no metrics such as precision, recall or ID switches.
- The count of "unique intruders" is of **tracker IDs**, which may fragment a single person.
- The test uses the **box center**. With perspective cameras, the feet point would be a more faithful reference for where the person stands on the ground.
- Any frame in which the person is inside counts as an intrusion, with no temporal filter, so quick crossings trigger alerts.
- Processing was done in batch on Kaggle. Latency for real-time use was not measured.

**Future work**

- Multiple simultaneous zones with different restriction levels.
- Graphical interface to define the zone per camera.
- Temporal filtering (N consecutive frames) to reduce false positives on quick crossings.
- Alert integration (webhook, email, dashboard).
- CI pipeline with GitHub Actions to run the tests automatically.
- Evaluation with annotated videos and using the feet point in the zone test.

### Resources

| Resource | Link |
|---|---|
| Output video (Hugging Face) | [marco1988/zone-intrusion-detection-bytetrack](https://huggingface.co/marco1988/zone-intrusion-detection-bytetrack) |
| Dataset (Kaggle) | [Construction Activity Recognition Dataset, Ehsaan Ali](https://www.kaggle.com/datasets/ehsaanali/construction-activity-recognition-dataset) |
| Notebook | [`notebooks/zone-intrusion-detection-bytetrack.ipynb`](notebooks/zone-intrusion-detection-bytetrack.ipynb) |
| Framework | [Ultralytics YOLOv8](https://docs.ultralytics.com/) and [ByteTrack](https://github.com/ifzhang/ByteTrack) |
| Related project | [ppe-detection-yolov8-training](https://github.com/MarcoCostaSilva/ppe-detection-yolov8-training) |
| Related project | [flood-area-segmentation-unet](https://github.com/MarcoCostaSilva/flood-area-segmentation-unet) |

### Author

Marco Aurélio Costa da Silva.

### Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/marco-costadasilva)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat&logo=gmail&logoColor=white)](mailto:marco.dev.data@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/MarcoCostaSilva)
[![Lattes](https://img.shields.io/badge/Lattes-CNPq-blue?style=flat)](https://lattes.cnpq.br/8887305754672433)
[![Portfolio](https://img.shields.io/badge/Portfolio-050D1A?style=flat&logo=githubpages&logoColor=00C8FF)](https://marcocostasilva.github.io)

<p align="right"><a href="#english">↑ Back to top</a></p>
