# Analisis de costos y prediccion - Obra Social.

## Descripcion:

Este proyecto analiza el comportamiento de costos de afiliados en una obra social y construye un modelo predictivo para estimar el costo total en base a diferencias variables.

Incluye un dashboard interactivo desarrollado con Streamlit para explorar los datos y visualizar resultados.


## Objetivos:
- Analizar los factores que influyen en el costo de afiliados.
- Identificar relaciones clave entre variables.
- Construir un modelo predictivo de costos.
- Visualizar los resultados en un dashboard interactivo.

## Principales Insights:
- La **cantidad de prestaciones** es el principak factor que impacta en el costo total.
- La **edad** tiene una relacion menor con el costo.
- El modelo predictivo logra capturar parcialmente el comportamiento real.
- Se pueden identificar afiliados criticos mediante un score de riesgo combinado.

## Modelo:
Se utilizo un modelo de regresion para predecir el costo total.

Metricas obtenidas:
- MAE: 220,508
- R2 Score: 0.36

El modelo presenta un error medio moderado y logra explicar parcialmente la variabilidad de los costos.

## Analisis de Riesgo:
Se desarrollo un modulo adicional para identificar afiliados de alto riesgo utilizando:
 - Z-score del costo total.
 - Ratio de internaciones.
 - Score combinado ponderado.

Esto permite clasificar afiliados en:
- Bajo.
- Medio.
- Alto.
- Critico.

Se generam datasets adicionales:
- 'afiliados_riesgo.csv'
- 'top_riesgo.csv'

## Dashboard:

El proyecto incluye un dashboard interactivo con:

- Filtros por zona y plan.
- Visualizacion de relaciones (scatter plots).
- Comparacion real vs predicho.
- Analisis por zona y tipo de plan.
- Top afiliados con mayor costo.
- Analisis y segmentacion de riesgo de afiliados.

## Tecnologias utilizadas:

- Python.
- Pandas.
- Matplotlib.
- Streamlit.
- Sickit-learn.


## Como ejecutar el proyecto:

1. Clonar el repositorio:

```bash
git clone http://https://github.com/Sergio-perez77/obra-social-analytics.git
cd obra-social-analitycs
