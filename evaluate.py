import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

train = pd.read_csv("data/splits/train.csv")
test = pd.read_csv("data/splits/test.csv")
target = "MedHouseVal"

X_train = train.drop(columns=target)
y_train = train[target]
X_test = test[X_train.columns]
y_test = test[target]

models = [
    ("Базова модель (медіана)", DummyRegressor(strategy="median")),
    ("Лінійна регресія", LinearRegression()),
]

print("| Модель | MAE на test.csv, USD |")
print("| --- | ---: |")

for name, model in models:
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    mae_usd = mean_absolute_error(y_test, predictions) * 100_000
    print(f"| {name} | {mae_usd:,.0f} |")
