from fastapi import FastAPI
from pathlib import Path
import joblib
from pydantic import BaseModel, Field
from typing import Literal
import pandas as pd
import numpy as np
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Creamos nuestra aplicación
app = FastAPI(title="DataFactory JoyDami")

# Cargamos el modelo exportado
ruta = Path(__file__).resolve().parent
# Configuramos los archivos del frontend
app.mount(
    "/static",
    StaticFiles(directory=ruta / "static"),
    name="static"
)
artefacto = joblib.load(ruta / "modelo_datafactory.joblib")

# Recuperamos el modelo y sus transformaciones
modelo = artefacto["modelo"]
encoder = artefacto["encoder"]
scaler = artefacto["scaler"]
umbral = artefacto["umbral"]

# Creamos nuestro primer endpoint
# Página principal de DataFactory
@app.get("/")
def inicio():
    return FileResponse(ruta / "static" / "index.html")

# Definimos los datos de entrada
class CorridaProduccion(BaseModel):
    id_maquina: Literal["M01", "M02", "M03"]
    turno: Literal["Dia", "Noche"]
    material: Literal["PP", "ABS", "PP_FV"]
    presion_config_simulada: float = Field(ge=65, le=80)
    velocidad_config_simulada: float = Field(ge=18, le=26)


# Endpoint de predicción
@app.post("/predecir")
def predecir(datos: CorridaProduccion):

    # Convertimos los datos en un DataFrame
    df = pd.DataFrame([datos.model_dump()])

    # Recuperamos las columnas originales
    columnas_categoricas = artefacto["columnas_categoricas"]
    columnas_numericas = artefacto["columnas_numericas"]

    # Codificamos las variables categóricas
    categoricas = encoder.transform(
        df[columnas_categoricas]
    )

    # Escalamos las variables numéricas
    numericas = scaler.transform(
        df[columnas_numericas]
    )

    # Unimos las variables transformadas
    X_preparado = np.hstack([
        categoricas,
        numericas
    ])

    # Calculamos la probabilidad de scrap elevado
    probabilidad = float(
        modelo.predict_proba(X_preparado)[0][1]
    )

    # Aplicamos nuestro umbral de clasificación
    prediccion = int(probabilidad >= umbral)

    return {
        "probabilidad_scrap_elevado": probabilidad,
        "umbral": umbral,
        "prediccion": prediccion,
        "resultado": "Scrap elevado" if prediccion == 1
                     else "Sin alerta"
    }