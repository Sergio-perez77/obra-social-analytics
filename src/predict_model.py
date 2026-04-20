import pandas as pd
from sklearn.model_selection import train_test_split 
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error 
import numpy as np
from sklearn.model_selection import RandomizedSearchCV


#cargo:
df = pd.read_csv("data/features_afiliados.csv")

#features:
df_model = df.copy()


#features(internaciones):

df_model["edad_x_prestaciones"] = df_model["edad"] * df_model["cantidad_prestaciones"]

df_model["edad_cuadrado"] = df_model["edad"] ** 2


#eliminar outliers extremos:
df_model = df_model[df_model["costo_total"] < df_model["costo_total"].quantile(0.99)]

#convertir variables categoricas:
df_model = pd.get_dummies(df_model, columns=["sexo", "plan", "zona"], drop_first=True)


#variables predictoras:
x = df_model.drop(columns=["id_afiliado", "costo_total"])

#target:
y = df_model["costo_total"]


#split:
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

#modelo:
rf = RandomForestRegressor(random_state=42, n_jobs=-1)

#espacio de busqueda:
param_dist = {
    "n_estimators": [200, 400, 600, 800], "max_depth": [10, 20, 30, None], "min_samples_split": [2, 5, 10], "min_samples_leaf": [1, 2, 4], "max_features": ["sqrt", "log2"]
}

#busqueda aleatoria:
search = RandomizedSearchCV(rf, param_distributions=param_dist, n_iter=10, cv=3, scoring="r2", random_state=42, n_jobs=-1)

search.fit(x_train, y_train)

print("Mejores parametros", search.best_params_)

model = search.best_estimator_

#evaluacion:
y_pred = model.predict(x_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print(f"MAE: {mae}")
print(f"R2 Score: {r2}")
print(f"MSE: {mse}")
print(f"RMSE: {rmse}")


#importancia de variables:
importancias = pd.DataFrame({"feature": x.columns, "importancia": model.feature_importances_}).sort_values(by="importancia", ascending=False)
print(importancias.head(10))

#guardo predicciones:
df_model["prediccion_costo"] = model.predict(x)
df_model.to_csv("data/afiliados_prediccion.csv", index=False)

print("Modelo entrenado y predicciones generadas")
