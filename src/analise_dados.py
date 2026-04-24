from leitura_dados import carregar_dados, iniciar_spark
from tratamento_dados import tratar_dados
from pyspark.sql.functions import sum, count, avg, min, max, round, rank,desc, col, count_distinct
import matplotlib.pyplot as plt

# --- Fluxo de Execução ---

# 1. Inicia a sessão
spark = iniciar_spark()

# 2. Carrega os dados
caminho = "dados/NovoBolsaFamilia25.csv"
df_inicial = carregar_dados(spark, caminho)

# 3. Trata os dados
df_analise = tratar_dados(df_inicial)

# 4. Consulta Teste
df_analise.show(5)

#Esquema do DataFrame
print("Esquema do DataFrame:")
df_analise.printSchema()

# Calcular o faturamento total
faturamento_total= df_analise.agg(
    sum("valor").alias("faturamento_total")
)
print(f"Faturamento Total: R$ {faturamento_total.collect()[0]['faturamento_total']:.2f}")

#Calcular media dos pagamentos
media_pagamentos = df_analise.agg(
    round(avg("valor"), 2).alias("media_pagamentos")
)
media_pagamentos.show()

#Ranking dos 5 estados com maiores pagamentos
ranking_estados = df_analise.groupBy("uf") \
    .agg(sum("valor").alias("total_pagamentos")) \
    .orderBy(col("total_pagamentos").desc()) \
    .limit(5)

ranking_estados.show()

#Função para analisar as parcelas recebidas por uma pessoa específica (CPF e nome)

def analise_parcelas_por_pessoa(df,cpf,nome):
    
    df_pessoa = (
        df.filter((col("cpf_favorecido") == cpf) & (df.nome_favorecido == nome))\
        .orderBy("ano_competencia", "mes_competencia"))
    
    resumo = (
        df_pessoa.agg(
            count("*").alias("quantidade_parcelas"),
            sum("valor").alias("total_recebido"),
            avg("valor").alias("media_parcela"))
    )
    return resumo, df_pessoa

cpf_exemplo = "***.295.298-**"  # Substitua pelo CPF desejado
nome = "ERICA CRISTINA RIBEIRO DA SILVA"  # Substitua pelo nome correspondente ao CPF

df_pessoa, resumo_pessoa = analise_parcelas_por_pessoa(df_analise, cpf_exemplo, nome)

df_pessoa.show(20,truncate=False)
print("Resumo:")
resumo_pessoa.show(15)

#Ranking das pessoas que mais receberam (por CPF)
ranking_pessoas = df_analise.groupBy("cpf_favorecido", "nome_favorecido") \
    .agg(
    sum("valor").alias("total_recebido"), 
    count("valor").alias("quantidade_parcelas")) \
    .orderBy(col("total_recebido").desc()) \

ranking_pessoas.show(30,truncate=False)

# Contagem distinta de CPFs no total de beneficiários
total_beneficiarios = df_analise.agg(
    count_distinct("cpf_favorecido").alias("total_unicos_cpf")
)

print("Quantidade Total de Beneficiários Únicos:")
total_beneficiarios.show()

# Quantidade de beneficiários por município
beneficiarios_por_municipio = df_analise.groupBy("nome_municipio").agg(
    count_distinct("cpf_favorecido").alias("quantidade_beneficiarios")
).orderBy("quantidade_beneficiarios", ascending=False)

print("Distribuição de Beneficiários por Município:")
beneficiarios_por_municipio.show(27)

# Quantidade de beneficiários por UF
beneficiarios_por_uf = df_analise.groupBy("uf").agg(
    count_distinct("cpf_favorecido").alias("quantidade_beneficiarios")
).orderBy("quantidade_beneficiarios", ascending=False)

print("Distribuição de Beneficiários por Estado:")
beneficiarios_por_uf.show(27)

#Grafico de barras Top 5 UFs com maior valor total pago
top_5_ufs = ranking_estados.limit(5).toPandas()
plt.figure(figsize=(10, 6))
plt.bar(top_5_ufs["uf"], top_5_ufs["total_pagamentos"])
plt.xlabel("Estado")
plt.ylabel("Valor Total Pago")
plt.title("Top 5 Estados com Maior Valor Total Pago")
plt.xticks(rotation=45)
plt.show()

#Gráfico de barras Top 5 pessoas que mais receberam
top_5_pessoas = ranking_pessoas.limit(5).toPandas()
plt.figure(figsize=(10, 6))
plt.bar(top_5_pessoas["nome_favorecido"], top_5_pessoas["total_recebido"])
plt.xlabel("Nome do Favorecido")
plt.ylabel("Total Recebido")
plt.title("Top 5 Pessoas que Mais Receberam")
plt.xticks(rotation=45)
plt.show()

#Grafico de barras Top 5 UFs com maior número de beneficiários
beneficiarios_por_uf.show(5)
top_5_ufs_beneficiarios = beneficiarios_por_uf.limit(5).toPandas()
plt.figure(figsize=(10, 6))
plt.bar(top_5_ufs_beneficiarios["uf"], top_5_ufs_beneficiarios["quantidade_beneficiarios"])
plt.xlabel("Estado")
plt.ylabel("Quantidade de Beneficiários")
plt.title("Top 5 Estados com Maior Número de Beneficiários")
plt.xticks(rotation=45)
plt.show()