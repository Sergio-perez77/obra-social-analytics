import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#cargo datos:
df = pd.read_csv("data/afiliados_prediccion.csv")

df["zona"] = "Centro"

if "zona_Norte" in df.columns:
    df.loc[df["zona_Norte"] == 1, "zona"] = "Norte"
if "zona_Sur" in df.columns:
    df.loc[df["zona_Sur"] == 1, "zona"] = "Sur"
if "zona_Oeste" in df.columns:
    df.loc[df["zona_Oeste"] == 1, "zona"] = "Oeste"

df["plan"] = "Basico"
if "plan_Premium" in df.columns: df.loc[df["plan_Premium"] == 1, "plan"] = "Premium"

#1-costo por zona:
df.groupby("zona")["costo_total"].mean().plot(kind="bar")
plt.title("Costo promedio por zona")
plt.ylabel("Costo")
plt.show()

#2-costo por plan:
df.groupby("plan")["costo_total"].mean().plot(kind="bar")
plt.title("Costo promedio por plan")
plt.ylabel("Costo")
plt.show()

#3-edad vs costo:
plt.figure(figsize=(10,6))
sample = df.sample(n=300, random_state=42)
plt.scatter(sample["edad"], sample["costo_total"], s=20, alpha=0.6)
z = np.polyfit(df["edad"], df["costo_total"], 1)
p = np.poly1d(z)
sorted_sample = sample.sort_values(by="edad")
plt.plot(sorted_sample["edad"], p(sorted_sample["edad"]), linewidth=3)
corr = sample["edad"].corr(sample["costo_total"])
plt.xlabel("Edad")
plt.ylabel("Costo")
plt.title("Edad vs Costo")
plt.grid(True, linestyle="--", linewidth=0.5)
plt.show()

#4 prestaciones vs costo:
plt.figure(figsize=(10,6))
sample = df.sample(n=300, random_state=42)
plt.scatter(sample["cantidad_prestaciones"], sample["costo_total"], s=20, alpha=0.6)
z = np.polyfit(df["cantidad_prestaciones"], df["costo_total"], 1)
p = np.poly1d(z)
sorted_sample = sample.sort_values(by="cantidad_prestaciones")
plt.plot(sorted_sample["cantidad_prestaciones"], p(sorted_sample["cantidad_prestaciones"]), linewidth=3)
corr = sample["cantidad_prestaciones"].corr(sample["costo_total"])
plt.xlabel("Prestaciones")
plt.ylabel("Costo")
plt.title("Prestaciones vs Costo")
plt.grid(True, linestyle="--", linewidth=0.5)
plt.show()

#5-real vs predicho:
plt.figure(figsize=(10,6))
plt.scatter(df["costo_total"], df["prediccion_costo"], s=20, alpha=0.6)
min_val =min(df["costo_total"].min(), df["prediccion_costo"].min())
max_val = max(df["costo_total"].max(), df["prediccion_costo"].max())
plt.plot([min_val, max_val], [min_val, max_val], linestyle="--", linewidth=3)
corr = df["costo_total"].corr(df["prediccion_costo"])
plt.xlabel("Real")
plt.ylabel("Predictivo")
plt.title(f"Real vs Predicho (corr={corr:.2f})")
plt.grid(True, linestyle="--", linewidth=0.5)
plt.show()

#6-top afiliados:
plt.figure()
top = df.sort_values(by="costo_total", ascending=False).head(10)
plt.barh(top["id_afiliado"].astype(str), top["costo_total"])
plt.xlabel("Costo")
plt.ylabel("ID Afiliado")
plt.title("Top 10 afiliados mas costosos")
plt.gca().invert_yaxis()
plt.show()


