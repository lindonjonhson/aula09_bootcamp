from etl import pipeline_calcular_kpi_de_vendas_consolidado
from utils_log import log_decorator

pasta_argumento: str = 'data'
formato_de_saida: list = ["csv", "parquet"]

pipeline_calcular_kpi_de_vendas_consolidado(pasta_argumento, formato_de_saida)