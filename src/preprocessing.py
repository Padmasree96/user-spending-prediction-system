from pyspark.sql.functions import col

def clean_data(df):
    df_clean = df.dropna()
    df_clean = df_clean.withColumn("amount", col("amount").cast("double"))
    df_clean = df_clean.withColumn("user_id", col("user_id").cast("int"))
    return df_clean
