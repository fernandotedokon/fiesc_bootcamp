# 🧱 Crack AI System - Sistema Inteligente de Detecção de Trincas em Estruturas de Concreto

---

## 📌 Visão Geral

O **Crack AI System** é uma solução baseada em Inteligência Artificial para detecção automática de **trincas e fissuras em paredes de concreto**, utilizando modelos de visão computacional (YOLOv8) integrados a uma API FastAPI e um dashboard analítico em Streamlit.

O sistema foi desenvolvido para substituir inspeções manuais, reduzindo falhas humanas, retrabalho e aumentando a qualidade das entregas na construção civil.

---

## 🎯 Objetivos

- Automatizar a inspeção visual de estruturas
- Detectar trincas e fissuras em imagens
- Fornecer API para integração com dispositivos móveis
- Armazenar histórico de inspeções
- Disponibilizar dashboard analítico
- Permitir execução em ambientes de baixo recurso computacional

---

## 🧠 Arquitetura da Solução

📷 Imagem (mobile/câmera)
↓
🧠 YOLOv8 (detecção de trincas)
↓
📡 FastAPI (backend IA)
↓
💾 SQLite (armazenamento)
↓
📊 Streamlit Dashboard (analytics)



# 3. Arquitetura da Solução

```text
Smartphone / Webcam
        ↓
Captura da Imagem
        ↓
Pré-processamento OpenCV
        ↓
Contours + HoughLinesP
        ↓
YOLOv8 Nano
        ↓
Bounding Boxes
        ↓
Contagem Final
        ↓
Aplicação Web
```

---

# 4. Estrutura do Projeto

```text
fiesc-bootcamp/
│
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI
│   │   ├── detector.py        # YOLO wrapper
│   │   ├── database.py        # SQLite
│   │   ├── models.py          # schemas
│   │   ├── services.py        # lógica
│   │   ├── utils.py           # retorna id
│   │   └── config.py
│   │
│   └── models/
│       └── best.pt
│   
├── data/
│   └── results.db              # Dados da imagem gravadas na predição
│
├── dashboard/
│   ├── app.py                  # Streamlit dashboard
│   ├── components.py                  
│   ├── database.py             # Consulta informação da predição    
│   └── metrics.py
│
├── datasets/
│   └── dataset/
│       ├── data.yaml
│       │
│       ├── images/
│       │   ├── train/   (~1241 imagens)
│       │   └── val/     (~310 imagens)
│       │
│       └── labels/
│               ├── train/   (~1241 labels)
│               └── val/     (~310 labels)
├── uploads/
│
├── report/
│   └── technical_report.md
│
├── requirements.txt
└── README.md


```

---

# 5. Tecnologias Utilizadas

| Tecnologia      | Finalidade             |
| --------------- | ---------------------- |
| Python          | Linguagem principal    |
| YOLOv8 Nano     | Detecção de objetos    |
| FastAPI         | API REST de inferência |
| OpenCV          | Visão Computacional    |
| Streamlit       | Dashboard analítico    |
| SQLLite         | Persistência de dados  |
| Panda           | Análise e métricas     |

---

## 🧠 Modelo de IA

O modelo utilizado é o:

👉 **YOLOv8n (nano)**

Características:

- Leve e rápido
- Ideal para dispositivos móveis
- Boa precisão para detecção de pequenas fissuras
- Fácil exportação para ONNX / TFLite

---


# 6. Configuração do Ambiente

# Criar ambiente virtual

## Windows

```bash
python -m venv .venv
```

---

# Ativar ambiente virtual

## PowerShell

```bash
.venv\Scripts\Activate.ps1
```

---

# Instalar dependências

```bash
pip install -r requirements.txt
```


# 7. Execução do Projeto

## 🧠 1. Iniciar API (FastAPI)

Esta na pasta backend
```bash
cd backend

uvicorn app.main:app --reload
```
A API ficará disponível em:
```bash
http://localhost:8000

http://127.0.0.1:8000/docs
```

## 📊 2. Iniciar Dashboard

```bash
streamlit run dashboard/app.py
```


### 📡 Endpoints da API
🔹 Health Check

```bash
GET /health
```

Resposta:
```bash
{ "status": "ok" }
```

🔹 Detecção de trincas

```bash
POST /predict
```

📌 Envio de arquivo:

Form-data:
file: imagem (.jpg/.png)

Resposta:
```bash
{
  "id": "uuid-gerado",
  "detections": [
    {
      "confidence": 0.92,
      "class": 0,
      "bbox": [x1, y1, x2, y2]
    }
  ]
}
```

## 📊 Dashboard

O dashboard fornece:

* 📈 Total de inspeções realizadas
* 📉 Total de trincas detectadas
* 📊 Média de confiança do modelo
* 📁 Histórico de imagens processadas
* 📊 Gráficos de distribuição de falhas


## 💾 Banco de Dados

O sistema utiliza SQLite para simplicidade e portabilidade.

Tabela principal:
```bash
detections
├── id
├── image_path
└── detections (JSON)
```


## ⚡ Performance e Otimização

Para execução em dispositivos com baixa capacidade:

* Modelo YOLOv8n (leve)
* Inferência otimizada
* Redução de resolução de imagem
* Exportação para ONNX/TFLite
* Processamento seletivo de frames


## 📱 Possíveis Extensões

### 🚀 Versão Mobile
* App Android / Flutter com câmera integrada
* Inferência local ou via API

### ☁️ Versão Cloud
* Deploy em AWS / GCP
* Docker + CI/CD

### 🧠 IA Avançada
* YOLOv8-seg (segmentação de trincas)
* Active Learning (modelo melhora com uso)
* Detecção de severidade da trinca

### 📊 Analytics avançado
* Mapa de falhas por obra
* Comparação de desempenho por equipe
* Evolução da qualidade ao longo do tempo

### 🏁 Resultados Esperados
* Redução de retrabalho na construção civil
* Aumento da qualidade das entregas
* Inspeção mais rápida e padronizada
* Diminuição da dependência de inspeção manual
