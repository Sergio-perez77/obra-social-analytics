import pandas as pd
import numpy as np

#cargo:
df_afiliados = pd.read_csv("data/afiliados.csv")
df_prestaciones = pd.read_csv("data/prestaciones.csv")

#limpio:
df_prestaciones["fecha"] = pd.to_datetime(df_prestaciones["fecha"])

#feature enginering:

#costo total por afiliados:
costo_por_afiliado = df_prestaciones.groupby("id_afiliado")["costo"].sum().reset_index()
costo_por_afiliado.rename(columns={"costo": "costo_total"}, inplace=True)

#cantidad de prestaciones:
frecuencia = df_prestaciones.groupby("id_afiliado").size().reset_index(name="cantidad_prestaciones")

#cantidad de internaciones:
internaciones = df_prestaciones[df_prestaciones["tipo"] == "internacion"].groupby("id_afiliado").size().reset_index(name="cantidad_internaciones")

#merge todo:
df_features = df_afiliados.merge(costo_por_afiliado, on="id_afiliado", how="left")
df_features = df_features.merge(frecuencia, on="id_afiliado", how="left")
df_features = df_features.merge(internaciones, on="id_afiliado", how="left")

#fix:
df_features["costo_total"] = df_features["costo_total"].fillna(0)
df_features["cantidad_prestaciones"] = df_features["cantidad_prestaciones"].fillna(0)

if "internaciones" not in df_features.columns:
    df_features["cantidad_internaciones"] = 0
else:
    df_features["internaciones"] = df_features["internaciones"].fillna(0)


#ratio internaciones:
df_features["ratio_internaciones"] = np.where(df_features["cantidad_prestaciones"] == 0, 0,
                                              df_features["cantidad_prestaciones"])

#costo promedio por prestacion:
df_features["costo_promedio"] = np.where(df_features["cantidad_prestaciones"] == 0, 0, df_features["costo_total"] / df_features["cantidad_prestaciones"])

#flag de alto uso:
df_features["alto_consumo"] = (df_features["costo_total"] > df_features["costo_total"].quantile(0.8)).astype(int)

#guardar:
df_features.to_csv("data/features_afiliados.csv", index=False)

print("features generadas correctamente")