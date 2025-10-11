from pyspark.sql import SparkSession
from pyspark.sql.functions import col, regexp_replace
import os, sys

# aponte exatamente para o python do seu venv
venv_py = r"C:\Users\Vitor Mello\Repos\ProjetoAcademico\Projeto-Academico-BigData\.venv311\Scripts\python.exe"
os.environ.setdefault("PYSPARK_PYTHON", venv_py)
os.environ.setdefault("PYSPARK_DRIVER_PYTHON", venv_py)

# (se quiser conferir)
print("Driver Python:", sys.executable)
print("Worker Python should be:", os.environ["PYSPARK_PYTHON"])

from pyspark.sql import SparkSession
spark = (SparkSession.builder
         .appName("BigDataTask")
         .master("local[*]")
         .getOrCreate())

spark = SparkSession.builder.appName("BigDataTask").getOrCreate()

sample_data = [{"name": "Alice", "age": 30}, 
               {"name": "Bob", "age": 25},
               {"name": "Cathy", "age": 27},
               {"name": "David", "age": 35}]

df = spark.createDataFrame(sample_data)

df.show()