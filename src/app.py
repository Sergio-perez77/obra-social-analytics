import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


st.set_page_config(layout="wide")

plt.style.use("seaborn-v0_8")


st.title("Analisis de Costos y Prediccion - Obra Social")

st.divider()

st.markdown("Analisis de costos y comportamiento de afiliados en una obra social. Incluye relaciones clave y evaluacion del modelo predictivo.")

#cargo datos:
df = pd.read_csv("data/afiliados_prediccion.csv")
df_riesgo = pd.read_csv("data/afiliados_riesgo.csv")

df["zona"] = "Centro"

if "zona_Norte" in df.columns:
    df.loc[df["zona_Norte"] == 1, "zona"] = "Norte"
if "zona_Sur" in df.columns:
    df.loc[df["zona_Sur"] == 1, "zona"] = "Sur"
if "zona_Oeste" in df.columns:
    df.loc[df["zona_Oeste"] == 1, "zona"] = "Oeste"

df["plan"] = "Basico"
if "plan_Premium" in df.columns: df.loc[df["plan_Premium"] == 1, "plan"] = "Premium"


#sidebar (filtros):
st.sidebar.header("Filtros")

zona = st.sidebar.selectbox("Zona", ["Todas"] + list(df["zona"].unique()))
plan = st.sidebar.selectbox("Plan", ["Todos"] + list(df["plan"].unique()))

nivel = st.sidebar.selectbox("Nivel de Riesgo", ["Todos"] + list(df_riesgo["nivel_riesgo"].dropna().unique()))

#aplico filtros:
df_filtered = df.copy()
df_filtered = df_filtered.merge(df_riesgo[["id_afiliado", "score_riesgo", "nivel_riesgo"]], on="id_afiliado", how="left")

if zona != "Todas":
    df_filtered = df_filtered[df_filtered["zona"] == zona]

if plan != "Todos":
    df_filtered = df_filtered[df_filtered["plan"] == plan]

if nivel != "Todos":
    df_filtered = df_filtered[df_filtered["nivel_riesgo"] == nivel]




#metricas:
st.subheader("Resumen general")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Costo promedio", f"${df_filtered['costo_total'].mean():,.0f}")

col2.metric("Costo maximo", f"${df_filtered['costo_total'].max():,.0f}")

col3.metric("Costo minimo", f"${df_filtered['costo_total'].min():,.0f}")

col4.metric("Afiliados", f"{len(df_filtered)}")

col1, col2 = st.columns(2)

st.divider()

with col1:
    st.subheader("Edad vs Costo")

    st.caption("Se observa una relacion leve entre edad y costo, indicando que no es el principal factor de gasto.")

    fig, ax = plt.subplots(figsize=(5,4))

    sample = df_filtered.sample(n=min(300, len(df_filtered)), random_state=42)

    ax.scatter(sample["edad"], sample["costo_total"], s=20, alpha=0.6)

    z = np.polyfit(sample["edad"], sample["costo_total"], 1)
    p = np.poly1d(z)

    sorted_sample = sample.sort_values(by="edad")
    ax.plot(sorted_sample["edad"], p(sorted_sample["edad"]), linewidth=2)

    ax.set_xlabel("Edad")
    ax.set_ylabel("Costo")

    st.pyplot(fig)


with col2:
    st.subheader("Prestaciones vs Costo")

    st.caption("Existe una relacion directa entre la cantidad de prestaciones y el costo total, siendo un factor clave.")

    fig, ax = plt.subplots(figsize=(5,4))

    sample = df_filtered.sample(n=min(300, len(df_filtered)), random_state=42)

    ax.scatter(sample["cantidad_prestaciones"], sample["costo_total"], s=20, alpha=0.6)

    z = np.polyfit(sample["cantidad_prestaciones"], sample["costo_total"], 1)
    p = np.poly1d(z)

    sorted_sample = sample.sort_values(by="cantidad_prestaciones")

    ax.plot(
        sorted_sample["cantidad_prestaciones"],
        p(sorted_sample["cantidad_prestaciones"]),
        linewidth=2
    )

    ax.set_xlabel("Prestaciones")
    ax.set_ylabel("Costo")

    st.pyplot(fig)

#real vs predicho:
st.subheader("Real vs Predicho")

st.caption("El modelo muestra correlacion moderada, capturando parcialmente el comportamiento real de los costos.")

corr = df_filtered["costo_total"].corr(df_filtered["prediccion_costo"])
st.caption(f"Correlacion entre valores reales y prediccion: {corr:.2f}")

fig, ax = plt.subplots(figsize=(6,4))
ax.scatter(df_filtered["costo_total"], df_filtered["prediccion_costo"], s=20, alpha=0.5)

min_val = min(df_filtered["costo_total"].min(), df_filtered["prediccion_costo"].min())
max_val = max(df_filtered["costo_total"].max(), df_filtered["prediccion_costo"].max())

ax.plot([min_val, max_val], [min_val, max_val], linestyle="--", linewidth=2)

ax.set_xlabel("Real")
ax.set_ylabel("Predicho")

st.pyplot(fig)

st.divider()

#costo por zona:
st.subheader("Costo Promedio por Zona")

fig, ax = plt.subplots()


df_filtered.groupby("zona")["costo_total"].mean().plot(kind="bar", ax=ax)   

ax.set_title("")
ax.grid(axis="y", linestyle="--", alpha=0.5)

ax.set_ylabel("Costo")

st.pyplot(fig)


#costo por plan:
st.subheader("Costo Promedio por Plan")

fig, ax = plt.subplots()

df_filtered.groupby("plan")["costo_total"].mean().plot(kind="bar", ax=ax)

ax.set_title("")
ax.grid(axis="y", linestyle="--", alpha=0.5)

ax.set_ylabel("Costo")

st.pyplot(fig)


#top afiliados:
st.subheader("Top 10 Afiliados mas costosos")

fig, ax = plt.subplots(figsize=(6,4))

top = df_filtered.sort_values(by="costo_total", ascending=False).head(10)

ax.barh(top["id_afiliado"].astype(str), top["costo_total"])

ax.grid(axis="x", linestyle="--", alpha=0.5)

ax.set_xlabel("Costo")
ax.set_ylabel("ID Afiliado")

ax.invert_yaxis()

st.pyplot(fig)

st.divider()

#distribucion de riesgo:
st.subheader("Distribucion de Riesgo")

fig, ax = plt.subplots()

df_filtered["nivel_riesgo"].value_counts().plot(kind="bar", ax=ax)

ax.set_ylabel("Cantidad")

st.pyplot(fig)

#top riesgo:
st.subheader("Top Afiliados de Alto Riesgo")

top_riesgo = df_filtered.sort_values(by="score_riesgo", ascending=False).head(10)

st.dataframe(top_riesgo[["id_afiliado", "score_riesgo", "nivel_riesgo"]])


