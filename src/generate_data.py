import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker("es_AR") # type: ignore

##Config:

N_AFILIADOS = 1000
N_PRESTACIONES = 10000

#Afiliados:

afiliados = []

for i in range(N_AFILIADOS):
    afiliados.append({
        "id_afiliado": i,
        "edad": random.randint(18, 85),
        "sexo": random.choice(["M", "F"]),
        "plan": random.choice(["Básico",  "Premium"]),
        "zona": random.choice(["Norte", "Sur", "Oeste", "CABA"])


    })

    df_afiliados = pd.DataFrame(afiliados)

    #Prestaciones:
    tipos = ["consulta", "estudio", "internacion"]

    descripciones = [
        "Dolor abdominal",
        "Control cardiologico",
        "Estudio de sangre",
        "Radiografia de torax",
        "Internacion por cirugia",
        "Chequeo general",
        "Dolor lumbar",
        "Problema respiratorio"
    ]

prestaciones = []

for i in range(N_PRESTACIONES):
    tipo = random.choice(tipos)

    if tipo == "consulta":
        costo = random.randint(5000, 15000)
    elif tipo == "estudio":
        costo = random.randint(15000, 50000)
    else:
        costo = random.randint(80000, 300000)

    fecha = datetime.now() - timedelta(days=random.randint(0, 365)) # type: ignore

    prestaciones.append({
        "id_prestacion": i,
        "id_afiliado": random.randint(0, N_AFILIADOS - 1),
        "fecha": fecha,
        "tipo": tipo,
        "costo": costo,
        "descripcion": random.choice(descripciones)
    })

df_prestaciones = pd.DataFrame(prestaciones)


#guardo csv:
df_afiliados.to_csv("data/afiliados.csv", index=False)
df_prestaciones.to_csv("data/prestaciones.csv", index=False)

print("Datos generados correctamente")

