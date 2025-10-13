# bigData/spark_cnpj.py
import re
from pyspark.sql import functions as F
from pyspark.sql.types import StringType, BooleanType
from .spark_utils import get_spark, read_empresas_df

UF_CANDIDATES = ["uf", "estado", "sg_uf", "state", "uf_empresa", "sigla_uf"]

# --- UDFs com tipos explícitos (não exigem Spark ativo no import) ---
only_digits_udf = F.udf(lambda s: None if s is None else re.sub(r"\D", "", s), StringType())

def _is_valid_cnpj_py(s: str) -> bool:
    if not s:
        return False
    cnpj = re.sub(r"\D", "", s)
    if len(cnpj) != 14 or len(set(cnpj)) == 1:
        return False
    def dv_calc(nums):
        pesos = list(range(len(nums)-7, 1, -1)) + list(range(9, 1, -1))
        ssum = sum(int(n) * w for n, w in zip(nums, pesos))
        r = ssum % 11
        return "0" if r < 2 else str(11 - r)
    d1 = dv_calc(cnpj[:12])
    d2 = dv_calc(cnpj[:12] + d1)
    return cnpj[-2:] == d1 + d2

is_valid_cnpj_udf = F.udf(_is_valid_cnpj_py, BooleanType())

uf_norm_udf = F.udf(
    lambda s: None if not s else (re.sub(r"[^A-Za-z]", "", str(s)).upper()[:2] or None),
    StringType()
)

def df_empresas_clean():
    spark = get_spark()
    df = read_empresas_df(spark)
    cols_lower = [c.lower() for c in df.columns]
    if "cnpj" not in cols_lower:
        raise ValueError(f"Coluna 'cnpj' não encontrada. Colunas: {df.columns}")
    cnpj_col = df.columns[cols_lower.index("cnpj")]
    return (
        df.withColumn("cnpj_dig", only_digits_udf(F.col(cnpj_col)))
          .filter(F.col("cnpj_dig").isNotNull() & (F.length("cnpj_dig") >= 8))
    )

def find_uf_column(df):
    cols_lower = {c.lower(): c for c in df.columns}
    for c in UF_CANDIDATES:
        if c in cols_lower:
            return cols_lower[c]
    return None

def top_by_uf(limit=27, distinct=True, min_count=1):
    df = df_empresas_clean()
    uf_col = find_uf_column(df)
    if not uf_col:
        return {"error": "Coluna de UF não encontrada.", "columns": df.columns}

    df = df.withColumn("uf_norm", uf_norm_udf(F.col(uf_col))).filter(F.col("uf_norm").isNotNull())

    if distinct:
        base = df.select("uf_norm", "cnpj_dig").dropDuplicates(["uf_norm", "cnpj_dig"])
        agg = base.groupBy("uf_norm").count()
    else:
        agg = df.groupBy("uf_norm").count()

    if min_count and min_count > 1:
        agg = agg.filter(F.col("count") >= F.lit(int(min_count)))

    out = agg.orderBy(F.desc("count"), F.asc("uf_norm")).limit(int(limit))
    rows = [{"uf": r["uf_norm"], "count": r["count"]} for r in out.collect()]
    return {"limit": int(limit), "distinct": bool(distinct), "min_count": int(min_count), "result": rows}
