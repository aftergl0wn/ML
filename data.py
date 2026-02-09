import kagglehub
import pandas as pd
from kagglehub import KaggleDatasetAdapter
from sklearn.preprocessing import StandardScaler


def extract_data():
    df_train = kagglehub.load_dataset(
        KaggleDatasetAdapter.PANDAS,
        "andonians/random-linear-regression",
        "train.csv",
    )

    df_test = kagglehub.load_dataset(
        KaggleDatasetAdapter.PANDAS,
        "andonians/random-linear-regression",
        "test.csv",
    )
    return df_train, df_test


def transform_data(df_train, df_test):
    df_train = df_train.dropna().drop_duplicates()
    df_test = df_test.dropna().drop_duplicates()
    X_train = df_train.loc[:, ["x"]]
    Y_train = df_train.loc[:, "y"]
    X_test = df_test.loc[:, ["x"]]
    Y_test = df_test.loc[:, "y"]
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, Y_train, X_test_scaled, Y_test


def save_data(X_train, Y_train, X_test, Y_test):
    train_final = pd.DataFrame(X_train, columns=["x_scaled"])
    train_final["target"] = Y_train.values
    test_final = pd.DataFrame(X_test, columns=["x_scaled"])
    test_final["target"] = Y_test.values
    train_final.to_parquet("train_data.parquet", engine="pyarrow")
    test_final.to_parquet("test_data.parquet", engine="pyarrow")


def pipline():
    df_train, df_test = extract_data()
    X_train, Y_train, X_test, Y_test = transform_data(df_train, df_test)
    save_data(X_train, Y_train, X_test, Y_test)


if __name__ == "__main__":
    pipline()
