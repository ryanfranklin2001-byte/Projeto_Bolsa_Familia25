from pyspark.sql import SparkSession
#Criando a função para iniciar o SparkSession
def iniciar_spark(app_name="Bolsa Familia"):
    spark = SparkSession.builder \
        .appName(app_name) \
        .master("local[*]") \
        .config("spark.driver.memory", "8g") \
        .config("spark.executor.memory", "8g") \
        .config("spark.sql.shuffle.partitions", "50") \
        .getOrCreate()
    return spark

#Criando a função para carregar os dados do CSV
def carregar_dados(spark, caminho_csv):
    return spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .option("sep", ";") \
        .option("encoding", "ISO-8859-1") \
        .csv(caminho_csv)