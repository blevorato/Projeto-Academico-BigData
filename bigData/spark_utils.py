# bigData/spark_utils.py
import os
from functools import lru_cache
from django.conf import settings
from pyspark.sql import SparkSession

def _get(name, default=None):
    return getattr(settings, name, default)

@lru_cache(maxsize=1)
def get_spark():
    app_name = _get("SPARK_APP_NAME", "BigDataCNPJAPI")
    builder = SparkSession.builder.appName(app_name).master("local[*]")

    builder = builder.config("spark.jars.packages", "org.postgresql:postgresql:42.7.3")
    return builder.getOrCreate()

def read_empresas_df(spark=None):
    """
    Lê a tabela via JDBC usando:
      settings.JDBC_URL, settings.JDBC_TABLE, settings.JDBC_PROPS (dict com user, password, driver).
    """
    if spark is None:
        spark = get_spark()

    url = settings.JDBC_URL
    table = settings.JDBC_TABLE
    props = dict(getattr(settings, "JDBC_PROPS", {}))

    # Sanidade mínima
    if not url or not table or "driver" not in props:
        raise RuntimeError(
            "Configure JDBC_URL, JDBC_TABLE e JDBC_PROPS (incluindo 'driver') no settings.py"
        )

    return (
        spark.read.format("jdbc")
        .option("url", url)
        .option("dbtable", table)
        .options(**props)   # user, password, driver
        .load()
    )
