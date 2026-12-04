import numpy as np
import pandas as pd
rng = np.random.default_rng(42)

# Cantidad de corridas de producción simuladas
n_registros = 200

# Identificadores únicos de cada corrida
ids = [f"R{i:03d}" for i in range(1, n_registros + 1)]

# Verificación de los primeros cinco identificadores
print(ids[:5])

# Máquinas disponibles en la fábrica ficticia
maquinas = ["M01", "M02", "M03"]

# Asignamos una máquina aleatoria a cada corrida
ids_maquinas = rng.choice(maquinas, size=n_registros)

# Turnos de producción
turnos = ["Dia", "Noche"]

# Asignamos un turno aleatorio a cada corrida
ids_turnos = rng.choice(turnos, size=n_registros)


# Códigos de piezas fabricadas
piezas = ["P001", "P002", "P003", "P004", "P005"]

# Asignamos una pieza aleatoria a cada corrida
ids_piezas = rng.choice(piezas, size=n_registros)


# Relacionamos cada pieza con su molde
moldes_por_pieza = {
    "P001": "MLD001",
    "P002": "MLD002",
    "P003": "MLD003",
    "P004": "MLD004",
    "P005": "MLD005"
}

# Asignamos el molde correspondiente a cada pieza
ids_moldes = [moldes_por_pieza[pieza] for pieza in ids_piezas]

# Definimos el material correspondiente a cada pieza
materiales_por_pieza = {
    "P001": "PP_FV",
    "P002": "PP",
    "P003": "ABS",
    "P004": "PP",
    "P005": "ABS"
}

# Asignamos el material según la pieza fabricada
ids_materiales = [
    materiales_por_pieza[pieza]
    for pieza in ids_piezas
]

# Simulamos la cantidad total fabricada por corrida
total_fabricado = rng.integers(
    low=80,
    high=201,
    size=n_registros
)

# Probabilidad ficticia de scrap del 8 %
probabilidad_scrap = 0.08

# Cantidad de piezas defectuosas por corrida
cantidad_scrap = rng.binomial(
    n=total_fabricado,
    p=probabilidad_scrap
)

# Calculamos las piezas buenas de cada corrida
cantidad_ok = total_fabricado - cantidad_scrap

# Calculamos la tasa de scrap de cada corrida
tasa_scrap = cantidad_scrap / total_fabricado

# Construimos el DataFrame de producción sintética
df_simulado = pd.DataFrame({
    "id_registro": ids,
    "id_maquina": ids_maquinas,
    "turno": ids_turnos,
    "id_pieza": ids_piezas,
    "id_molde": ids_moldes,
    "material": ids_materiales,
    "total_fabricado": total_fabricado,
    "cantidad_scrap": cantidad_scrap,
    "cantidad_ok": cantidad_ok,
    "tasa_scrap": tasa_scrap
})

# Generamos las fechas posibles de octubre de 2026
fechas_posibles = pd.date_range(
    start="2026-10-01",
    end="2026-10-31",
    freq="D"
)

# Asignamos una fecha aleatoria a cada corrida
df_simulado["fecha"] = rng.choice(
    fechas_posibles,
    size=n_registros
)

# Relacionamos cada pieza con su orden de fabricación ficticia
ordenes_por_pieza = {
    "P001": "OF001",
    "P002": "OF002",
    "P003": "OF003",
    "P004": "OF004",
    "P005": "OF005"
}

# Asignamos la orden correspondiente a cada pieza
df_simulado["id_orden"] = [
    ordenes_por_pieza[pieza]
    for pieza in df_simulado["id_pieza"]
]

# Definimos cinco operarios ficticios
operarios = ["OP001", "OP002", "OP003", "OP004", "OP005"]

# Asignamos un operario a cada corrida
df_simulado["id_operario"] = rng.choice(
    operarios,
    size=n_registros
)

# Simulamos la duración de cada corrida de producción
df_simulado["duracion_horas"] = rng.uniform(
    low=2,
    high=6,
    size=n_registros
).round(2)

# Calculamos la productividad de cada corrida
df_simulado["piezas_ok_por_hora"] = (
    df_simulado["cantidad_ok"] /
    df_simulado["duracion_horas"]
).round(2)

# Generamos horarios de inicio según el turno
horas_inicio = []

for turno in df_simulado["turno"]:
    if turno == "Dia":
        hora = rng.integers(6, 12)
    else:
        hora = rng.integers(18, 24)

    horas_inicio.append(hora)

# Incorporamos la hora de inicio al DataFrame
df_simulado["hora_inicio"] = horas_inicio

# Calculamos la hora de finalización en formato decimal
df_simulado["hora_fin_decimal"] = (
    df_simulado["hora_inicio"] +
    df_simulado["duracion_horas"]
)

# Convertimos horas decimales al formato HH:MM
def convertir_hora(hora_decimal):
    minutos_totales = round(hora_decimal * 60)
    horas = (minutos_totales // 60) % 24
    minutos = minutos_totales % 60

    return f"{horas:02d}:{minutos:02d}"


# Convertimos los horarios del dataset
df_simulado["hora_inicio_hhmm"] = (
    df_simulado["hora_inicio"].apply(convertir_hora)
)

df_simulado["hora_fin"] = (
    df_simulado["hora_fin_decimal"].apply(convertir_hora)
)

# Simulamos valores de configuración de inyección
df_simulado["presion_config_simulada"] = rng.integers(
    low=65,
    high=81,
    size=n_registros
)

df_simulado["velocidad_config_simulada"] = rng.integers(
    low=18,
    high=27,
    size=n_registros
)

# Guardamos una versión de prueba sin sobrescribir el CSV original
df_simulado.to_csv(
    "DataFactory_simulado_prueba.csv",
    index=False
)

# Definimos los tipos de defectos simulados
tipos_defectos = [
    "Pieza incompleta",
    "Rebaba no recuperable",
    "Chispeado",
    "Quemadura por gas"
]

# Definimos las probabilidades ficticias
probabilidades_defectos = [0.45, 0.25, 0.20, 0.10]

# Distribuimos el scrap entre los cuatro tipos de defectos
distribucion_defectos = [
    rng.multinomial(
        n=int(scrap),
        pvals=probabilidades_defectos
    )
    for scrap in df_simulado["cantidad_scrap"]
]

# Creamos una lista para guardar los defectos
filas_defectos = []

# Recorremos las 200 corridas de producción
for i, id_registro in enumerate(df_simulado["id_registro"]):

    # Recuperamos los defectos de cada corrida
    cantidades = distribucion_defectos[i]

    # Relacionamos cada defecto con su cantidad
    for tipo, cantidad in zip(tipos_defectos, cantidades):

        # Guardamos solamente cantidades mayores a cero
        if cantidad > 0:
            filas_defectos.append({
                "id_registro": id_registro,
                "tipo_defecto": tipo,
                "cantidad": int(cantidad)
            })

# Construimos la tabla de defectos
df_defectos = pd.DataFrame(filas_defectos)

# Sumamos los defectos por corrida
defectos_por_registro = df_defectos.groupby("id_registro")["cantidad"].sum()

# Comparamos con el scrap del dataset principal
scrap_por_registro = df_simulado.set_index("id_registro")["cantidad_scrap"]

# Comprobamos que todas las cantidades coincidan
assert defectos_por_registro.reindex(
    scrap_por_registro.index, fill_value=0
).equals(scrap_por_registro)

# Guardamos los defectos en un archivo de prueba
df_defectos.to_csv(
    "Defectos_Produccion_prueba.csv",
    index=False
)

