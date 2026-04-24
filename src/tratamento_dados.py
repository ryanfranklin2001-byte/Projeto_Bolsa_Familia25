from pyspark.sql.functions import col, regexp_replace, substring

#Criando a função para tratar os dados

def tratar_dados(df):
    colunas_padrao = {
        "MÊS COMPETÊNCIA": "data_competencia",
        "MÊS REFERÊNCIA": "data_referencia", 
        "UF": "uf" , 
        "CÓDIGO MUNICÍPIO SIAFI": "codigo_municipio_siaf",
        "NOME MUNICÍPIO": "nome_municipio",
        "CPF FAVORECIDO": "cpf_favorecido",
        "NIS FAVORECIDO": "nis_favorecido",
        "NOME FAVORECIDO": "nome_favorecido",
        "VALOR PARCELA": "valor"
    }
    
    df_tratado = df
    for antiga, nova in colunas_padrao.items():
        df_tratado = df_tratado.withColumnRenamed(antiga, nova)

    df_final = df_tratado.dropna() \
        .withColumn("valor", 
            regexp_replace(
                regexp_replace(col("valor"), r"\.", ""), 
                ",", "."
            ).cast("decimal(10,2)")
        ) \
        .withColumn("Ano_competencia", substring(col("data_competencia").cast("string"), 1, 4)) \
        .withColumn("Mes_competencia", substring(col("data_competencia").cast("string"), 5, 2))
    
    return df_final   

    
   