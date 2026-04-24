# 📊 Análise de Dados do Bolsa Família com PySpark

<p align="center">
  <img src="https://img.shields.io/badge/PySpark-Big%20Data-orange?style=for-the-badge&logo=apachespark">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-orange?style=for-the-badge&logo=jupyter">
  <img src="https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow?style=for-the-badge">
</p>

---

## 🚀 Sobre o Projeto

Este projeto realiza uma análise de dados do programa **Bolsa Família**, utilizando processamento distribuído com **PySpark**.

A ideia principal é explorar grandes volumes de dados e extrair insights relevantes sobre distribuição de renda no Brasil 🇧🇷.

---

## 🎯 Objetivos

✔️ Analisar pagamentos por município
✔️ Identificar estados com maior volume de recursos
✔️ Explorar estatísticas dos benefícios
✔️ Utilizar SQL dentro do Spark
✔️ Trabalhar com dados em escala (Big Data)

---

## 🧰 Tecnologias Utilizadas

* 🐍 Python
* ⚡ PySpark
* 📊 Pandas
* 📓 Jupyter Notebook

---

## 📂 Estrutura do Projeto

```
PROJETO BOLSA FAMILIA
├── 📁 dados
├── 📁 notebooks
│   └── 📓 analise_exploratoria.ipynb
├── 📁 src
│   └── 🐍 processamento.py
├── 📁 venv
├── 📄 .gitignore
└── 📄 Readme.md
```

---

## 📥 Fonte dos Dados

Os dados utilizados neste projeto são públicos e foram obtidos através do Portal da Transparência do Governo Federal.

🔗 Acesse diretamente:
https://portaldatransparencia.gov.br/download-de-dados/bolsa-familia-pagamentos?authuser=0

📌 Origem: Portal da Transparência - Governo Federal (GOV.BR)

---

## ⚙️ Como Configurar o Ambiente

### 1️⃣ Instalar dependências

```bash
pip install pyspark pandas jupyter
```

---

### 2️⃣ Configurar o Java (obrigatório)

Verifique se o Java está instalado:

```bash
java -version
```

Caso não esteja, instale o **Java 17 LTS** e configure a variável `JAVA_HOME`.

---

## ▶️ Como Executar o Projeto

### Passo 1: Iniciar o Jupyter

```bash
jupyter notebook
```

---

### Passo 2: Abrir o notebook

```
notebooks/Analise-Bolsa.ipynb
```

---

### Passo 3: Executar as células

Execute célula por célula para acompanhar a análise 🔥

---

## 🔍 Etapas da Análise

### 📥 1. Leitura dos Dados

* Arquivo CSV (`;` como separador)
* Encoding `ISO-8859-1`
* Schema automático

---

### 🧹 2. Tratamento de Dados

* Padronização de nomes de colunas
* Conversão de valores monetários
* Limpeza de dados inconsistentes

---

### 📊 3. Análise por Município

* Total de valores pagos 💰
* Quantidade de beneficiários 👥

---

### 🧠 4. Consultas SQL

Uso de SQL diretamente no Spark:

```sql
SELECT UF, SUM(VALOR_PARCELA)
FROM bolsa_familia
GROUP BY UF
```

---

### 📈 5. Estatísticas

* Média
* Valor mínimo
* Valor máximo

---

### 🏆 6. Ranking

Top municípios com maior volume de pagamentos

---

## 📸 Exemplo de Resultado

| Município | UF | Total Pago |
| --------- | -- | ---------- |
| Exemplo   | SP | 1.000.000  |

---

## 💡 Insights Possíveis

* 📍 Concentração de renda por região
* 📊 Distribuição dos benefícios
* 🏙️ Municípios mais dependentes do programa

---

## 🚀 Possíveis Melhorias

* 📊 Visualizações com Matplotlib / Seaborn
* 🌐 Dashboard interativo (Streamlit / Power BI)
* ⏳ Análise temporal
* 🤖 Machine Learning

---

## 🤝 Contribuição

```bash
git clone https://github.com/ryanfranklin2001-byte/Projeto-Bolsa-Familia/tree/master
```

---

## 📜 Licença

Este projeto é de uso educacional 📚

---

## 👨‍💻 Autor

**Ryan Franklin Guedes de Araujo Silva**
🎓 Analista de dados | Dados & Tecnologia

---

<p align="center">
  💡 Projeto focado em aprendizado de Big Data com PySpark
</p>