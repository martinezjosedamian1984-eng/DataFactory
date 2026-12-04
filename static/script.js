// Recuperamos el formulario y el panel de resultados
const formulario = document.getElementById("form-prediccion");
const resultado = document.getElementById("resultado");

// Escuchamos el envío del formulario
formulario.addEventListener("submit", async (evento) => {

    evento.preventDefault();

    // Recuperamos los datos ingresados
    const datos = {
        id_maquina: document.getElementById("id_maquina").value,
        turno: document.getElementById("turno").value,
        material: document.getElementById("material").value,
        presion_config_simulada: Number(
            document.getElementById("presion").value
        ),
        velocidad_config_simulada: Number(
            document.getElementById("velocidad").value
        )
    };

    resultado.textContent = "Analizando corrida de producción...";

    try {

        // Enviamos los datos a FastAPI
        const respuesta = await fetch("/predecir", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(datos)
        });

        if (!respuesta.ok) {
            throw new Error("Error en la solicitud");
        }

        // Recuperamos la predicción
        const prediccion = await respuesta.json();

        const probabilidad = prediccion.probabilidad_scrap_elevado;
const umbral = prediccion.umbral;

const cercaDelUmbral = Math.abs(probabilidad - umbral) < 0.001;

const porcentaje = (probabilidad * 100).toFixed(
    cercaDelUmbral ? 4 : 2
);

const porcentajeVisible =
    cercaDelUmbral &&
    Number(porcentaje) === umbral * 100
        ? (prediccion.prediccion === 0 ? "< " : "≥ ") +
          (umbral * 100).toFixed(4)
        : porcentaje;

        const clase = prediccion.prediccion === 1
            ? "alerta"
            : "normal";

        // Mostramos el resultado en pantalla
        resultado.innerHTML = `
            <h3 class="${clase}">
                ${prediccion.resultado}
            </h3>

            <div class="probabilidad ${clase}">
               ${porcentajeVisible}% 
            </div>

            <p>Probabilidad estimada de scrap elevado</p>

            <p>Umbral de decisión: ${prediccion.umbral * 100}%</p>

            <p>Modelo: Regresión Logística</p>
        `;

    } catch (error) {

        resultado.textContent =
            "No se pudo realizar la predicción.";

        console.error(error);
    }
});

// ==========================================
// SIMULADOR ECONÓMICO DE UMBRALES
// ==========================================

// Resultados de la evaluación del notebook
const umbrales = [
    { umbral: 50, recall: 42.9, fp: 14, fn: 4 },
    { umbral: 40, recall: 57.1, fp: 22, fn: 3 },
    { umbral: 30, recall: 71.4, fp: 30, fn: 2 }
];

// Recuperamos los controles del HTML
const costoFP = document.getElementById("costo-fp");
const costoFN = document.getElementById("costo-fn");

const sliderFP = document.getElementById("slider-fp");
const sliderFN = document.getElementById("slider-fn");

const tablaEconomica = document.getElementById("tabla-economica");
const barrasEconomicas = document.getElementById("barras-economicas");

const mejorUmbral = document.getElementById("mejor-umbral");
const ahorroEconomico = document.getElementById("ahorro-economico");

// Formato monetario argentino
function formatoMoneda(valor) {
    return "$" + valor.toLocaleString("es-AR");
}

// Calculamos los costos económicos
function actualizarEconomia() {

    const fp = Math.max(0, Number(costoFP.value));
    const fn = Math.max(0, Number(costoFN.value));

    const resultados = umbrales.map(item => ({
        ...item,
        costo: (item.fp * fp) + (item.fn * fn)
    }));

    // Buscamos los costos mínimo y máximo
    const menorCosto = Math.min(
        ...resultados.map(item => item.costo)
    );

    const mayorCosto = Math.max(
        1, ...resultados.map(item => item.costo)
    );

    // Identificamos el mejor umbral o posibles empates
    const mejores = resultados.filter(
        item => item.costo === menorCosto
    );

    // Actualizamos la tabla
    tablaEconomica.innerHTML = resultados.map(item => `
        <tr class="${item.costo === menorCosto
            ? "umbral-seleccionado" : ""}">

            <td>${item.umbral}%</td>
            <td>${item.recall}%</td>
            <td>${item.fp}</td>
            <td>${item.fn}</td>
            <td>${formatoMoneda(item.costo)}</td>

        </tr>
    `).join("");

    // Actualizamos las barras sin recrearlas
    resultados.forEach(item => {

        const barra = document.getElementById(
            `barra-${item.umbral}`
        );

        const etiqueta = document.getElementById(
            `etiqueta-${item.umbral}`
        );

        etiqueta.textContent =
            `Umbral ${item.umbral}% | ${formatoMoneda(item.costo)}`;

        barra.style.width =
            `${(item.costo / mayorCosto) * 100}%`;

        barra.classList.toggle(
            "barra-optima",
            item.costo === menorCosto
        );
    });

    // Mostramos el umbral más conveniente
    mejorUmbral.textContent = mejores.map(
        item => `${item.umbral}%`
    ).join(" / ");

    // Calculamos la reducción respecto al 50%
    const ahorro = resultados[0].costo - menorCosto;

    ahorroEconomico.textContent = formatoMoneda(ahorro);
}

// Creamos la estructura inicial del gráfico
barrasEconomicas.innerHTML = umbrales.map(item => `
    <div class="fila-costo">

        <span id="etiqueta-${item.umbral}"></span>

        <div class="detalle-errores">
            <span class="detalle-fp">
                Falsos positivos: ${item.fp}
            </span>

            <span class="detalle-fn">
                Falsos negativos: ${item.fn}
            </span>
        </div>

        <div class="barra-fondo">
            <div class="barra-costo"
                 id="barra-${item.umbral}"
                 style="width: 0%;">
            </div>
        </div>

    </div>
`).join("");

// Sincronizamos los controles deslizantes
sliderFP.addEventListener("input", () => {
    costoFP.value = sliderFP.value;
    actualizarEconomia();
});

sliderFN.addEventListener("input", () => {
    costoFN.value = sliderFN.value;
    actualizarEconomia();
});

// Sincronizamos los campos numéricos
function sincronizarCosto(campo, slider) {

    const valor = Math.max(
        0,
        Math.min(Number(slider.max), Number(campo.value) || 0)
    );

    campo.value = valor;
    slider.value = valor;

    actualizarEconomia();
}

costoFP.addEventListener("input", () => {
    sincronizarCosto(costoFP, sliderFP);
});

costoFN.addEventListener("input", () => {
    sincronizarCosto(costoFN, sliderFN);
});

// Botón para restablecer los valores originales
document.getElementById("restablecer-costos")
    .addEventListener("click", () => {

        costoFP.value = 10000;
        costoFN.value = 150000;

        sliderFP.value = 10000;
        sliderFN.value = 150000;

        actualizarEconomia();
    });

// Ejecutamos el cálculo inicial
actualizarEconomia();
