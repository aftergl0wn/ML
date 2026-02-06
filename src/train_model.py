import pandas as pd
import joblib
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt


df_train = pd.read_parquet("train_data.parquet")
df_test = pd.read_parquet("test_data.parquet")

X_train = df_train[["x_scaled"]]
y_train = df_train["target"]

X_test = df_test[["x_scaled"]]
y_test = df_test["target"]


pipeline = Pipeline([
    ("model", LinearRegression())
]) # данные уже маштабированы

pipeline.fit(X_train, y_train)


y_pred = pipeline.predict(X_test)

print("MSE:", mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))


plt.scatter(X_test, y_test, label="True")
plt.plot(X_test, y_pred, label="Predicted")
plt.legend()
plt.show()


joblib.dump(pipeline, "linear_regression_pipeline.joblib")