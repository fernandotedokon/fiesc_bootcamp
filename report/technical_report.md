# RELATÓRIO TÉCNICO

# Sistema Inteligente de Detecção de Trincas e Fissuras em Paredes de Concreto Utilizando Inteligência Artificial

---

## 1. Resumo Executivo

Este projeto apresenta o desenvolvimento de uma solução baseada em Inteligência Artificial para detecção automática de trincas e fissuras em paredes de concreto. A solução foi concebida para auxiliar o processo de inspeção de qualidade na construção civil, reduzindo falhas humanas, retrabalho e custos operacionais.

O sistema utiliza técnicas de Visão Computacional e Deep Learning para identificar automaticamente fissuras em imagens capturadas por dispositivos móveis, fornecendo a localização exata das ocorrências por meio de caixas delimitadoras (bounding boxes).

A arquitetura proposta foi desenvolvida utilizando o modelo YOLOv8 para detecção de objetos, uma API REST construída com FastAPI para processamento das imagens e um dashboard analítico desenvolvido em Streamlit para acompanhamento dos resultados.

---

# 2. Introdução

A inspeção de qualidade em empreendimentos da construção civil é uma etapa crítica para garantir a durabilidade, segurança e qualidade estética das edificações.

Atualmente, a identificação de trincas e fissuras ocorre de forma manual, sendo realizada por profissionais especializados. Entretanto, fatores como fadiga, subjetividade da análise e grande volume de inspeções podem resultar em falhas na detecção.

Essas falhas podem gerar impactos significativos, incluindo:

* Necessidade de retrabalho;
* Aumento de custos operacionais;
* Comprometimento da qualidade do acabamento;
* Insatisfação dos clientes.

Diante desse cenário, torna-se viável a utilização de técnicas de Inteligência Artificial para automatizar o processo de inspeção visual.

---

# 3. Objetivos

## 3.1 Objetivo Geral

Desenvolver um sistema inteligente capaz de detectar automaticamente trincas e fissuras em paredes de concreto utilizando técnicas de Visão Computacional e Deep Learning.

## 3.2 Objetivos Específicos

* Identificar fissuras em imagens digitais;
* Determinar a localização das falhas estruturais;
* Automatizar o processo de inspeção visual;
* Disponibilizar uma API para integração com dispositivos móveis;
* Armazenar histórico das inspeções realizadas;
* Disponibilizar métricas e indicadores através de dashboard.

---

# 4. Descrição do Problema

O cliente relatou que o processo atual de inspeção apresenta limitações decorrentes da análise manual realizada pelos colaboradores.

Entre os principais desafios identificados estão:

* Cansaço físico durante longos períodos de inspeção;
* Possibilidade de falhas humanas;
* Variabilidade entre diferentes inspetores;
* Dificuldade de padronização do processo.

Como consequência, algumas trincas podem não ser identificadas antes das etapas de acabamento, gerando retrabalho e aumento dos custos da obra.

---

# 5. Base de Dados

O conjunto de dados disponibilizado pelo cliente é composto por:

```text
dataset/
├── images/
└── labels/
```

As imagens representam superfícies de concreto contendo trincas e fissuras.

Os arquivos de rótulo seguem o padrão YOLO:

```text
<class_id> <x_center> <y_center> <width> <height>
```

Onde:

* class_id: classe do objeto;
* x_center: coordenada X central normalizada;
* y_center: coordenada Y central normalizada;
* width: largura da região anotada;
* height: altura da região anotada.

---

# 6. Metodologia

## 6.1 Abordagem

O problema foi tratado como uma tarefa de Detecção de Objetos (Object Detection).

A estratégia adotada consiste em:

1. Receber imagem da parede;
2. Processar imagem utilizando modelo YOLOv8;
3. Detectar regiões contendo trincas;
4. Retornar localização e nível de confiança.

---

## 6.2 Modelo Utilizado

Foi selecionado o modelo YOLOv8n (Nano), pertencente à família YOLO (You Only Look Once).

### Justificativas

* Baixo consumo computacional;
* Alta velocidade de inferência;
* Compatibilidade com dispositivos móveis;
* Excelente desempenho em tarefas de detecção.

---

## 6.3 Fluxo de Processamento

```text
Imagem
   ↓
YOLOv8
   ↓
Detecção de Trincas
   ↓
API FastAPI
   ↓
Banco de Dados
   ↓
Dashboard
```

---

# 7. Arquitetura da Solução

## Arquitetura Geral

```text
┌───────────────────┐
│ Dispositivo Móvel │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│     FastAPI       │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│   YOLOv8 Model    │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│      SQLite       │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ Streamlit Dashboard│
└───────────────────┘
```

---

# 8. Tecnologias Utilizadas

| Tecnologia   | Finalidade                     |
| ------------ | ------------------------------ |
| Python 3.10+ | Linguagem principal do sistema |
| YOLOv8       | Detecção de trincas            |
| OpenCV       | Manipulação de imagens         |
| FastAPI      | API REST                       |
| SQLite       | Persistência de dados          |
| Pandas       | Tratamento de dados            |
| Streamlit    | Dashboard analítico            |

---

# 9. Implementação

## Backend

O backend foi desenvolvido utilizando FastAPI.

Principais funcionalidades:

* Upload de imagens;
* Inferência do modelo;
* Registro das inspeções;
* Consulta de histórico.

### Endpoints

#### Health Check

```http
GET /health
```

#### Detecção

```http
POST /predict
```

---

## Dashboard

O dashboard permite visualizar:

* Quantidade de imagens processadas;
* Quantidade de trincas detectadas;
* Histórico de inspeções;
* Indicadores operacionais.

---

# 10. Banco de Dados

Foi utilizado SQLite devido à simplicidade de implantação.

Estrutura principal:

```text
detections
├── id
├── image_path
├── total_detections
├── detections
└── created_at
```

---

# 11. Critérios de Avaliação da Solução

A solução foi desenvolvida considerando os critérios definidos no desafio.

## Organização e Estruturação

* Arquitetura modular;
* Separação de responsabilidades;
* Facilidade de manutenção.

## Criatividade

* Automação completa da inspeção;
* Dashboard para acompanhamento operacional;
* Possibilidade de execução embarcada.

## Clareza das Decisões

* Escolha do YOLOv8 pela eficiência computacional;
* Utilização do FastAPI para integração simples;
* Persistência leve utilizando SQLite.

## Capacidade Analítica

* Geração de métricas operacionais;
* Histórico completo das inspeções;
* Possibilidade de análise de qualidade ao longo do tempo.

---

# 12. Resultados Esperados

Espera-se obter:

* Aumento da taxa de detecção de fissuras;
* Redução do retrabalho;
* Maior padronização do processo de inspeção;
* Redução da dependência exclusiva da análise humana;
* Melhoria da qualidade dos empreendimentos entregues.

Métricas recomendadas:

* Precision;
* Recall;
* F1-Score;
* mAP@50;
* Tempo médio de inferência.

---

# 13. Possíveis Evoluções

Como trabalhos futuros, recomenda-se:

* Implantação em dispositivos móveis Android;
* Utilização de YOLOv8-Seg para segmentação precisa;
* Integração com PostgreSQL;
* Deploy em nuvem;
* Pipeline MLOps para reentreinamento automático;
* Classificação da severidade das fissuras.

---

# 14. Conclusão

O sistema desenvolvido demonstra a viabilidade da aplicação de Inteligência Artificial no processo de inspeção de qualidade da construção civil.

A utilização de modelos de Deep Learning permite automatizar a identificação de trincas e fissuras com rapidez e precisão, contribuindo para a redução de retrabalho, melhoria da qualidade dos empreendimentos e aumento da satisfação dos clientes.

Além disso, a arquitetura proposta apresenta baixo custo computacional e pode ser facilmente expandida para aplicações industriais em larga escala.
