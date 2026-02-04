from pyspark.ml.evaluation import RegressionEvaluator

def evaluate_model(predictions):
    evaluator = RegressionEvaluator(
        labelCol="total_spend",
        predictionCol="prediction",
        metricName="rmse"
    )
    rmse = evaluator.evaluate(predictions)
    return rmse
