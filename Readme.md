

# ⚡ Data Engineering Pipeline | Bolsa Família Analysis 2025

<p align="center">
  <img src="https://img.shields.io/badge/Status-Production--Ready-00FFA3?style=for-the-badge&logo=github" alt="Status">
  <img src="https://img.shields.io/badge/Engine-PySpark-E25A1C?style=for-the-badge&logo=apachespark" alt="Spark">
</p>

---

## 🛰️ Visão Geral do Sistema

Este repositório contém uma solução de **Big Data de ponta a ponta** para processamento e análise dos dados socioeconômicos do programa Bolsa Família (2025). O projeto foi arquitetado para demonstrar competências avançadas em:
* **Processamento Distribuído** com Apache Spark.
* **Arquitetura de Código Modular** (Separation of Concerns).
* **Otimização de Performance** (Shuffle tuning e Memory Management).
## 📂 Arquitetura de Diretórios

```bash
PROJETO BOLSA FAMILIA
├── 📁 dados
├── 📁 notebooks
│   └── 📓 analise_exploratoria.ipynb
├── 📁 src
│   └── 🐍 analise_dados.py
│   └── 🐍 leitura_dados.py
│   └── 🐍 tratamento_dados.py
├── 📁 venv
├── 📄 .gitignore
├── 📄 Readme.md
└── 📄 Requeriments.txt
```
└──
## 🛠️ Stack Tecnológica

| Componente | Tecnologia | Função |
| :--- | :--- | :--- |
| **Linguagem** | `Python 3.10+` | Core development |
| **Processamento** | `Apache Spark (PySpark)` | Engine de processamento distribuído |
| **Manipulação** | `Pandas` | Conversão para visualização de pequena escala |
| **Data Viz** | `Matplotlib` | Geração de insights gráficos |
| **Ambiente** | `Jupyter / Venv` | Desenvolvimento e experimentação |

## 🚀 Implementação Técnica 

## 📥 Fonte dos Dados

Os dados utilizados neste projeto são públicos e foram obtidos através do Portal da Transparência do Governo Federal.

🔗 Acesse diretamente:
https://portaldatransparencia.gov.br/download-de-dados/bolsa-familia-pagamentos?authuser=0

📌 Origem: Portal da Transparência - Governo Federal (GOV.BR)

---
### 1. Governança e Ingestão (`leitura_dados.py`)
O pipeline inicia com uma configuração otimizada de `SparkSession`. Foram aplicados ajustes de memória e paralelismo para evitar o gargalo de *shuffle*:
-   `spark.driver.memory: 8g`
-   `spark.sql.shuffle.partitions: 50`

### 2. Camada de Transformação (`tratamento_dados.py`)
Foco em **Data Cleaning** e **Schema Enforcement**:
-   Normalização de colunas para `snake_case`.
-   Tratamento de strings monetárias complexas usando `regexp_replace`.
-   Extração de dimensões temporais (`Ano/Mês`) para análise de séries.

### 3. Analytics Engine (`analise_dados.py`)
Cálculo de KPIs de larga escala utilizando funções nativas do Spark SQL para máxima performance:
-   Faturamento total e ticket médio por beneficiário.
-   Agrupamentos geográficos (UF/Município).
-   Ranking de distribuição de renda.

## 📊 Insights & Visualizações

O pipeline gera automaticamente análises de distribuição regional, permitindo identificar os polos de maior investimento governamental e a densidade de beneficiários por estado através de gráficos integrados.

##  1 - ⚙️ Instalação e Uso

1. **Clonar e Configurar:**
   ```bash
   git clone [https://github.com/ryanfranklin2001-byte/projeto-bolsa-familia.git](https://github.com/ryanfranklin2001-byte/projeto-bolsa-familia.git)

   cd projeto-bolsa-familia
   ```

# 2. Instalar Dependências:
  
  ### ⚙️ Criando Ambiente Virtual
  ```bash
  python -m venv .venv
  venv\Scripts\activate
   ```
   ## 🧠 Instalando Bibliotecas
   ```bash
   pip install pyspark pandas matplotlib Jupyter

   ou

   pip install -r requeriments.txt
   ```

# 3.Executar Pipeline:
   ```bash
   python analise_dados.py
   ```

---
## 📊 Resultados e Insights (Exemplos)

Com base na execução do pipeline sobre o dataset de 2025, os seguintes KPIs foram extraídos para suportar a tomada de decisão:

### 1. Concentração Regional de Investimentos
A análise identificou as 5 Unidades da Federação com maior volume de repasses. Este insight permite entender onde a demanda por assistência social é mais crítica e como o orçamento federal está sendo distribuído geograficamente.

* **Top 5 UFs por Valor Pago:** (Visualização gerada via Matplotlib no módulo de Analytics).

### 2. Distribuição por Município
O pipeline processou a densidade de beneficiários por código SIAFI, revelando disparidades significativas entre capitais e municípios do interior, auxiliando na identificação de polos regionais de vulnerabilidade.

### 3. Ticket Médio e Performance
Através de funções de agregação do Spark, calculamos o valor médio das parcelas e o faturamento total do programa para o período de competência.
* **KPI de Faturamento:** Processamento de milhões de registros em segundos graças à arquitetura de partições do Spark.
* **Qualidade de Dados:** 100% de integridade nos tipos decimais após o tratamento de strings monetárias complexas.

### 📈 Exemplos de Visualizações
O notebook de pesquisa (`analise_exploratoria.ipynb`) gera gráficos de barras que comparam:
- Os 5 estados com maior número de beneficiários ativos.
- O ranking das 5 pessoas/famílias com maior recebimento acumulado no período (identificação de perfis específicos).
---

<p align="center">
  🚀 <strong>Core Engineering Team</strong><br>
  Ryan Franklin • Mikael Nicolas • Wilson Ferreira • Samuel Duarte • Davi Santos
</p>

<p align="center">
  🧪 <i>Data Engineering & Infrastructure Specialists</i>
</p>