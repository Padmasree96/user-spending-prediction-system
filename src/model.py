from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression

def prepare_ml_data(ml_dataset, feature_cols):
    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
    ml_ready = assembler.transform(ml_dataset).select("features", "total_spend")
    return ml_ready, assembler

def train_model(train_data):
    lr = LinearRegression(
        featuresCol="features",
        labelCol="total_spend"
    )
    model = lr.fit(train_data)
    return model
