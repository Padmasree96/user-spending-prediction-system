from pyspark.sql.functions import sum, count, avg, when

def build_user_features(df_clean):

    ml_features = df_clean.groupBy("user_id").agg(
        sum("amount").alias("total_spend"),
        avg("amount").alias("avg_transaction_value"),
        count("*").alias("transaction_count")
    )

    df_feat = df_clean \
        .withColumn("food_spend", when(df_clean.category=="Food", df_clean.amount).otherwise(0)) \
        .withColumn("travel_spend", when(df_clean.category=="Travel", df_clean.amount).otherwise(0)) \
        .withColumn("books_spend", when(df_clean.category=="Books", df_clean.amount).otherwise(0)) \
        .withColumn("entertainment_spend", when(df_clean.category=="Entertainment", df_clean.amount).otherwise(0))

    category_features = df_feat.groupBy("user_id").agg(
        sum("food_spend").alias("food_total"),
        sum("travel_spend").alias("travel_total"),
        sum("books_spend").alias("books_total"),
        sum("entertainment_spend").alias("entertainment_total")
    )

    df_pay = df_clean \
        .withColumn("upi_use", when(df_clean.payment_mode=="UPI", 1).otherwise(0)) \
        .withColumn("card_use", when(df_clean.payment_mode=="Card", 1).otherwise(0)) \
        .withColumn("cash_use", when(df_clean.payment_mode=="Cash", 1).otherwise(0))

    payment_features = df_pay.groupBy("user_id").agg(
        sum("upi_use").alias("upi_count"),
        sum("card_use").alias("card_count"),
        sum("cash_use").alias("cash_count")
    )

    ml_dataset = ml_features \
        .join(category_features, on="user_id", how="inner") \
        .join(payment_features, on="user_id", how="inner")

    return ml_dataset
