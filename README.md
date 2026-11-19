
# DataFactory 🏭

## Análisis de scrap en la industria autopartista

Proyecto individual desarrollado para la Tecnicatura Superior en Ciencia de Datos e Inteligencia Artificial del Instituto Nuevos Aires (INA).

### Objetivo

Analizar los factores asociados con la generación de scrap en la fabricación de piezas plásticas por inyección y explorar modelos de Machine Learning para identificar corridas con mayor riesgo de defectos.

### Problema identificado

La organización utiliza órdenes de fabricación en papel y registros manuales de producción.

Esto puede provocar información incompleta sobre las piezas NO OK, sus cantidades y los códigos de defectos, dificultando el análisis histórico del scrap.

### Metodología

- Construcción de un dataset sintético de 200 corridas de producción.
- Validación de calidad y consistencia de datos.
- Análisis exploratorio de datos (EDA).
- Ingeniería de variables con One-Hot Encoding y StandardScaler.
- Clasificación binaria del riesgo de scrap.
- Entrenamiento de Regresión Logística y Random Forest.
- Evaluación mediante matrices de confusión, accuracy, precision, recall y F1-score.
- Análisis económico hipotético de errores de clasificación.

### Tecnologías utilizadas

Python, Pandas, NumPy, Matplotlib, scikit-learn, Jupyter Notebook y excel web.

### Archivos principales

- `EDA_DataFactory.ipynb`: análisis exploratorio, modelos y evaluación.
- `DataFactory_simulado.csv`: registros sintéticos de producción.
- `Defectos_Produccion.csv`: distribución simulada de defectos.
- `DataFactory_JoyDami.xlsx`: planilla de producción y seguimiento de indicadores.

### Limitaciones

Los datos utilizados son sintéticos. No representan mediciones reales de la fábrica.

Los modelos son experimentales y no están validados para una implementación industrial.

### Próximos pasos

Mejorar la calidad de los registros, incorporar datos reales representativos y desarrollar un prototipo de visualización y predicción.
