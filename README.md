# DataFactory 🏭

## Sistema de Analítica Industrial y Predicción de Scrap

Proyecto individual desarrollado para la Tecnicatura Superior en Ciencia de Datos e Inteligencia Artificial del Instituto Nuevos Aires (INA).

**Autor:** José Damián Martinez  
**Año:** 2026

---

## Objetivo

Desarrollar un prototipo de analítica industrial que permita analizar la producción, identificar corridas con mayor riesgo de scrap y evaluar económicamente diferentes umbrales de clasificación mediante técnicas de Ciencia de Datos, Machine Learning y Business Intelligence.

## Problemática industrial

El proyecto está inspirado en procesos de fabricación de piezas plásticas por inyección para la industria autopartista.

La utilización de órdenes de fabricación en papel y registros manuales puede provocar información incompleta sobre las piezas NO OK, sus cantidades y los códigos de defectos, dificultando el análisis histórico del scrap y la toma de decisiones.

## Datos utilizados

Se construyó un dataset sintético de 200 corridas de producción correspondientes a octubre de 2026.

Las principales variables incluyen:

- Máquina inyectora.
- Turno de producción.
- Material utilizado.
- Configuración de presión.
- Configuración de velocidad.
- Cantidad de piezas fabricadas.
- Cantidad de piezas OK y NO OK.
- Horas de producción.
- Tipos de defectos.

Los datos son simulados y no contienen registros internos de una empresa.

## Metodología

1. Construcción del dataset sintético.
2. Validación de calidad y consistencia de datos.
3. Análisis exploratorio de datos (EDA).
4. Ingeniería de variables mediante One-Hot Encoding y StandardScaler.
5. Clasificación binaria del riesgo de scrap.
6. Entrenamiento y comparación de Regresión Logística y Random Forest.
7. Evaluación mediante matrices de confusión, accuracy, precision, recall y F1-score.
8. Selección de Regresión Logística para la aplicación web.
9. Evaluación económica de los umbrales de clasificación.
10. Exportación del modelo mediante Joblib.
11. Desarrollo de una API con FastAPI.
12. Construcción de un dashboard industrial con Power BI.
13. Integración de los componentes en una aplicación web.

## Componentes del sistema

### 1. Simulador predictivo de scrap

Permite ingresar los parámetros de una corrida de producción y obtener una estimación de la probabilidad de scrap elevado mediante un modelo de Regresión Logística.

El modelo utiliza un umbral operativo del 30 %, priorizando la detección de corridas con riesgo de scrap elevado.

La aplicación devuelve:

- Probabilidad estimada.
- Clasificación del riesgo.
- Umbral de decisión.
- Modelo utilizado.

### 2. Simulador económico de umbrales

Permite modificar los costos hipotéticos asociados con los errores de clasificación:

- **Falso positivo:** inspección innecesaria.
- **Falso negativo:** scrap elevado no detectado.

La evaluación se realiza sobre 40 corridas de prueba.

| Umbral | Recall | Falsos positivos | Falsos negativos |
|---|---:|---:|---:|
| 50 % | 42,9 % | 14 | 4 |
| 40 % | 57,1 % | 22 | 3 |
| 30 % | 71,4 % | 30 | 2 |

Con los costos hipotéticos originales de $10.000 por falso positivo y $150.000 por falso negativo, el umbral del 30 % presenta el menor costo estimado entre las alternativas evaluadas.

| Umbral | Costo estimado (ARS) |
|---|---:|
| 50 % | $740.000 |
| 40 % | $670.000 |
| 30 % | $600.000 |

La reducción estimada respecto al umbral del 50 % es de $140.000.

El simulador económico no modifica automáticamente el umbral operativo del modelo predictivo.

### 3. Dashboard de producción y calidad industrial

Dashboard desarrollado con Power BI Desktop y alojado en Power BI Service.

Incluye seis indicadores principales:

| Indicador | Resultado |
|---|---:|
| Producción total | 28.636 |
| Piezas OK | 26.347 |
| Total scrap | 2.289 |
| Tasa de scrap | 7,99 % |
| Horas de producción | 806,63 |
| Productividad (piezas OK/hora) | 32,66 |

Visualizaciones:

- Tasa de scrap por máquina.
- Producción total por turno.
- Distribución de defectos.
- Evolución diaria del scrap.

Segmentadores:

- Máquina inyectora.
- Turno.
- Material.
- Período de producción.

![Dashboard industrial DataFactory](static/dashboard_powerbi.png)

La aplicación web incorpora una vista previa estática y un enlace al informe interactivo en Power BI Service.

El acceso interactivo requiere una cuenta autorizada de Microsoft debido a las restricciones de publicación pública de la organización.

## Arquitectura del sistema

```text
Datos simulados
      |
      v
Python + Pandas + Scikit-learn
      |
      v
Modelo de Regresión Logística
      |
      v
FastAPI
      |
      v
Aplicación web (HTML, CSS y JavaScript)
      |
      +-- Simulador predictivo
      |
      +-- Simulador económico
      |
      +-- Dashboard de Power BI
```

## Tecnologías utilizadas

| Área | Tecnologías |
|---|---|
| Lenguaje | Python 3.14.4 |
| Procesamiento de datos | Pandas, NumPy |
| Visualización | Matplotlib |
| Machine Learning | Scikit-learn |
| Exportación del modelo | Joblib |
| Backend | FastAPI, Uvicorn, Pydantic |
| Frontend | HTML5, CSS3, JavaScript |
| Business Intelligence | Power BI, Power Query, DAX |
| Análisis exploratorio | Jupyter Notebook |
| Planillas de cálculo | Excel Web |
| Control de versiones | Git, GitHub |
| Entorno de desarrollo | Ubuntu, Visual Studio Code |

## Archivos principales

```text
DataFactory/
├── app.py
├── requirements.txt
├── modelo_datafactory.joblib
├── generar_datos.py
├── EDA_DataFactory.ipynb
├── EDA_DataFactory_limpio.ipynb
├── DataFactory_simulado.csv
├── Defectos_Produccion.csv
├── DataFactory_JoyDami.xlsx
├── power_bi/
│   └── DataFactory_JoyDami.pbix
├── static/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── dashboard_powerbi.png
├── .gitignore
└── README.md
```

## Instalación y ejecución local

Clonar el repositorio:

```bash
git clone https://github.com/martinezjosedamian1984-eng/DataFactory.git
cd DataFactory
```

Crear un entorno virtual utilizando Python 3.14.4:

```bash
python3.14 -m venv .venv
```

Activar el entorno virtual en Linux:

```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
uvicorn app:app --reload
```

Abrir en el navegador:

http://127.0.0.1:8000

Documentación interactiva de la API:

http://127.0.0.1:8000/docs

## Aplicación online

DataFactory se encuentra desplegado en Render.

🔗 https://datafactory.onrender.com

La aplicación permite utilizar los simuladores predictivo
y económico, además de visualizar el dashboard industrial.

El alojamiento utiliza el plan gratuito de Render, por lo
que el primer acceso puede demorar debido a la suspensión
del servidor por inactividad.

El informe interactivo de Power BI requiere una cuenta
autorizada de Microsoft.

## Limitaciones

- Los datos utilizados son sintéticos y no representan mediciones reales de una fábrica.
- El modelo es experimental y requiere validación independiente con datos reales.
- Los costos económicos son hipotéticos.
- La probabilidad estimada no representa directamente el porcentaje de piezas defectuosas.
- El umbral del 30 % corresponde al escenario evaluado y no constituye una regla industrial universal.
- El acceso al informe interactivo de Power BI está sujeto a permisos de Microsoft.

## Próximos pasos

- Incorporar datos reales representativos y anonimizados.
- Mejorar la calidad de los registros de producción.
- Ampliar el volumen de datos para el entrenamiento.
- Validar el rendimiento y la generalización del modelo.
- Evaluar la implementación del sistema en un entorno industrial real.

---

**DataFactory | Ciencia de Datos aplicada a la industria**

Proyecto académico orientado a la integración de analítica descriptiva, analítica predictiva y evaluación económica para la toma de decisiones.