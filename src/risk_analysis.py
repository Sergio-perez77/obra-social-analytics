"""
Script de analisis de riesgo de afiliados.
Genera:
- Score de riesgo.
- Clasificacion por niveles.
- Dataset de afiliados de alto riesgo.
"""

import pandas as pd
import numpy as np

#cargo:
df = pd.read_csv("data/features_afiliados.csv")

#metricas:

#z-score de costo:
df["z_costo"] = (df["costo_total"] - df["costo_total"].mean()) / df["costo_total"].std()

#score de riesgo combinado:
df["score_riesgo"] = (df["z_costo"] * 0.6 + df["ratio_internaciones"] * 0.4)

#clasificacion:

df["nivel_riesgo"] = pd.cut(
    df["score_riesgo"],
    bins=[-np.inf, 0, 1, 2, np.inf],
    labels=["Bajo", "Medio", "Alto", "Critico"]
)

#Top AFILLIADOS PROBLEMATICOS:
top_riesgo = df.sort_values(by="score_riesgo", ascending=False).head(20)

#guardo:
df.to_csv("data/afiliados_riesgo.csv", index=False)
top_riesgo.to_csv("data/top_riesgo.csv", index=False)

print("Analisis de riesgo generado")