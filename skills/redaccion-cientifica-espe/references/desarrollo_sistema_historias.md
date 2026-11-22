# Bitácora Técnica de Desarrollo y Fuente de Verdad para la Metodología del Artículo Científico

Este documento constituye la **fuente oficial destilada de ingeniería, desarrollo algorítmico y diseño experimental** para la redacción de la sección de **Desarrollo / Metodología del Sistema** del artículo científico de la Universidad de las Fuerzas Armadas ESPE. Sincroniza dinámicamente el progreso real de la aplicación de software a partir del documento activo en Google Docs.

---

## 1. Metadatos de la Fuente y Acceso en Google Docs

| Parámetro | Detalle Oficial |
| --- | --- |
| **Documento en Google Docs** | `DesarrolloHistoriasUsuario` |
| **Google Drive Document ID** | `1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs` |
| **Enlace Web de Consulta** | [https://docs.google.com/document/d/1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs/edit](https://docs.google.com/document/d/1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs/edit) |
| **Comando CLI de Sincronización** | `gdocs readonly read 1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs --comments=false` |
| **Repositorio de Código Fuente** | [https://github.com/FaridHinojoza/V.I.git](https://github.com/FaridHinojoza/V.I.git) |
| **Especificación Base de Requisitos** | `Requisitos_Sistema_VI` (Google Drive ID: `1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`) |
| **Estado del Desarrollo al 22/11/2026** | Historias US-01, US-02 y US-03 implementadas e integradas (3 de 10 culminadas) |

---

## 2. Matriz de Progreso y Trazabilidad de Historias de Usuario (US-01 a US-10)

| Código | Épica | Historia de Usuario | Requisitos Asociados | Caso de Prueba | Estado en el Software | Rol en la Redacción del Artículo |
| :---: | :---: | --- | :---: | :---: | :---: | --- |
| **US-01** | EP-01 | Autenticación con sesión única no recurrente y recuperación de contraseña en dos pasos. | RF-01, RF-02, RNF-03, RNF-08 | CP-01 | **Implementada e Integrada** | Módulo de seguridad, control de acceso y aislamiento de sesión en la arquitectura. |
| **US-02** | EP-01 | Conexión de cámara en tiempo real con controles de inicio y detención sin controles de reproducción. | RF-03, RNF-01, RNF-08 | CP-02 | **Implementada e Integrada** | Subsistema de adquisición continua de flujo de video y pipeline asíncrono con WebSockets. |
| **US-03** | EP-01 | Delimitación interactiva de cerco virtual en memoria de cuatro a seis vértices sobre HTML5 Canvas. | RF-04, RF-05, RF-06, RNF-04, RNF-05 | CP-03 | **Implementada e Integrada** | **Núcleo de la contribución**: Formulación matemática, Shoelace, Ray-Casting y dinamismo manual. |
| **US-04** | EP-02 | Inferencia YOLO sobre CPU y memoria RAM aislando el área del cerco virtual sin recortar personas. | RF-07, RNF-01, RNF-02 | CP-04 | Planificada (En curso) | Etapa de detección espacialmente acotada pre-inferencia y bounding box con margen de seguridad. |
| **US-05** | EP-02 | Seguimiento continuo de peatones con ByteTrack y telemetría de las seis métricas operativas. | RF-08, RF-11, RNF-01 | CP-04 | Planificada | Mecanismo de rastreo liviano por ID y cálculo temporal de FPS, latencia de inferencia y recursos. |
| **US-06** | EP-03 | Motor de merodeo por tiempo de permanencia acumulado y trayectorias recurrentes. | RF-09, RNF-01 | CP-05 | Planificada | Modelo algorítmico espacio-temporal de merodeo y análisis cinemático del desplazamiento peatonal. |
| **US-07** | EP-03 | Deslizadores de umbrales en vivo sin reiniciar video y máquina de estados finitos del cerco. | RF-10, RF-12 | CP-05 | Planificada | Dinamismo de umbrales en caliente y máquina de estados: Normal, En Observación y Alerta Confirmada. |
| **US-08** | EP-03 | Captura automática de evidencia visual en formato JPEG y almacenamiento en base de datos. | RF-13, RF-14, RNF-07 | CP-06 | Planificada | Subsistema de registro de alertas y generación de evidencia forense validable. |
| **US-09** | EP-04 | Modo de evaluación experimental para archivos MP4 con comparativa dual de seis métricas. | RF-15, RNF-06, RNF-07 | CP-07 | Planificada | **Metodología experimental**: Comparativa controlada Con Cerco Virtual frente a Escena Completa. |
| **US-10** | EP-04 | Historial de alertas con filtros, descarga de reportes estructurados en CSV o JSON y despliegue. | RF-16, RNF-08 | CP-08 | Planificada | Consolidación de resultados numéricos para la discusión experimental y reproducibilidad. |

---

## 3. Fundamentos Matemáticos y Algorítmicos para la Sección Metodológica

### 3.1. Formulación Geométrica del Cerco Virtual Dinámico (US-03)
El cerco virtual se modela como un polígono bidimensional convexo o cóncavo simple compuesto por una secuencia ordenada de $N$ vértices:

$$V = \{(x_1, y_1), (x_2, y_2), \dots, (x_N, y_N)\}, \quad \text{con } 4 \le N \le 6$$

Donde cada coordenada $(x_i, y_i) \in [0.0, 1.0] \times [0.0, 1.0]$ se encuentra normalizada con respecto al ancho $W$ y alto $H$ del cuadro de video, asegurando independencia respecto a la resolución de captura o pantalla.

### 3.2. Superficie y Porcentaje de Área Ocupada (Fórmula del Agrimensor / Shoelace)
El cálculo de la superficie espacial acotada por el cerco virtual dentro del fotograma se determina aplicando la fórmula del agrimensor de Gauss:

$$A = \frac{1}{2} \left| \sum_{i=1}^{N} (x_i y_{i+1} - x_{i+1} y_i) \right|, \quad \text{con } (x_{N+1}, y_{N+1}) = (x_1, y_1)$$

El porcentaje de cobertura espacial respecto a la escena completa se calcula de manera directa como:

$$\text{Área Procesada (\%)} = A \times 100$$

Esta métrica constituye el parámetro de reducción dimensional que correlaciona de forma analítica el área evaluada con la disminución del costo computacional de la inferencia.

### 3.3. Algoritmo de Cruce de Rayos para Discriminación de Inclusión Peatonal (Ray-Casting)
Para evaluar si un peatón rastreado con coordenadas de anclaje $(x_p, y_p)$ correspondientes al punto inferior central de su caja delimitadora se encuentra dentro del área de vigilancia, se implementa el algoritmo de cruce de rayos basado en el teorema de la curva de Jordan:

1. Se traza una semirrecta horizontal dirigida hacia el infinito positivo desde $(x_p, y_p)$ en la dirección paralela al eje horizontal de la imagen.
2. Se contabiliza el número total de intersecciones $K$ entre dicha semirrecta y las aristas del polígono $[(x_i, y_i), (x_{i+1}, y_{i+1})]$.
3. La condición de pertenencia espacial se establece formalmente como:

$$\text{Inclusión}(x_p, y_p) = \begin{cases} \text{Verdadero}, & \text{si } K \equiv 1 \pmod 2 \\ \text{Falso}, & \text{si } K \equiv 0 \pmod 2 \end{cases}$$

La complejidad computacional de esta comprobación es estrictamente lineal $O(N)$ con $N \le 6$, consumiendo una fracción despreciable de tiempo de procesador en CPU (menos de 0.05 milisegundos por individuo evaluado).

### 3.4. Aislamiento Espacial Pre-Inferencia sin Recorte de Personas (US-04, RNF-02, RF-07)
A diferencia de los enfoques convencionales que ejecutan la detección sobre el fotograma completo y aplican el cerco como un simple filtro posterior, el sistema propuesto aísla la región de interés antes de la etapa de detección profunda:
1. A partir de los vértices de $V$, se extraen las coordenadas extremas de la caja envolvente mínima:
   $$x_{\min} = \min(x_i), \quad y_{\min} = \min(y_i), \quad x_{\max} = \max(x_i), \quad y_{\max} = \max(y_i)$$
2. Se añade un margen de seguridad proporcional $\delta$ para preservar la silueta completa de los peatones cuyos centros o pies se ubiquen en el borde del cerco:
   $$\text{ROI} = [\max(0, x_{\min} - \delta), \max(0, y_{\min} - \delta), \min(1, x_{\max} + \delta), \min(1, y_{\max} + \delta)]$$
3. Se somete a inferencia del modelo YOLO únicamente el subfotograma recortado, reduciendo drásticamente la cantidad de operaciones de convolución en CPU.

### 3.5. Máquina de Estados Finitos de Vigilancia del Cerco (US-03, US-07)
El cerco virtual opera bajo una máquina de estados determinista de tres niveles:
* **Estado Normal (Representación cromática verde):** Cerco activo cerrado sin peatones detectados en condición de estancia sospechosa.
* **Estado en Observación (Representación cromática amarilla):** Uno o más peatones detectados dentro del polígono cuyos tiempos de permanencia o conteo de recurrencia satisfacen $0 < t \le t_{\text{umbral}}$.
* **Estado de Alerta Confirmada (Representación cromática roja):** Se cumple la condición crítica de merodeo cuando el tiempo de estancia acumulado de un mismo identificador supera el umbral configurado ($t > t_{\text{umbral}}$) o se detecta un patrón de retorno reiterado a la zona vigilada. Este estado dispara la persistencia atómica de la evidencia visual y métricas en base de datos.

---

## 4. Telemetría Operativa y Protocolo de Evaluación Experimental Dual (US-09)

### 4.1. Conjunto de las Seis Métricas Operativas en Tiempo Real (RF-11)
El sistema instrumenta la recolección continua de seis métricas objetivas para cuantificar el costo computacional y la exactitud:
1. **Velocidad de Procesamiento (FPS):** Tasa efectiva de cuadros procesados por segundo.
2. **Tiempo de Inferencia (milisegundos):** Latencia combinada de la etapa de extracción y procesamiento visual.
3. **Área Procesada (porcentaje):** Proporción del cuadro sometida a análisis según la superficie delimitada por el cerco.
4. **Uso de Procesador (porcentaje de CPU):** Carga computacional instantánea registrada en el servidor mediante temporizadores de precisión.
5. **Consumo de Memoria Volátil (megabytes de RAM):** Ocupación de memoria física demandada por el proceso.
6. **Conteo Peatonal y Alertas (unidades enteras):** Total de individuos rastreados simultáneamente dentro del cerco y número de eventos de merodeo confirmados.

### 4.2. Diseño Experimental Dual para la Validación Científica
Para demostrar la hipótesis planteada en el objetivo de la investigación, el sistema incorpora un banco de pruebas experimental (Modo Evaluación) sobre secuencias de video idénticas en formato MP4:
* **Condición de Control (Escena Completa):** Inferencia indiscriminada sobre el 100 % del cuadro sin delimitación previa.
* **Condición Experimental (Con Cerco Virtual Dinámico):** Delimitación manual de un polígono de cuatro a seis vértices sobre el primer cuadro y procesamiento acotado a la región de interés.
* **Registro de Datos:** Generación de archivos estructurados en formato CSV y JSON con las series temporales de las seis métricas fotograma a fotograma, permitiendo comparar de manera reproducible la tasa de cuadros por segundo y el consumo de recursos frente a las mediciones de referencia de la literatura científica.

---

## 5. Guía de Redacción Académica para la Sección de Desarrollo del Manuscrito

Al redactar o actualizar la sección de Desarrollo / Metodología del artículo científico basándose en esta fuente de verdad, el redactor debe seguir estrictamente estas directrices:

1. **Cumplimiento Inviolable de las Reglas de Estilo ESPE:**
   * Cero uso de emoticones o símbolos informales en todo el documento.
   * Prohibido utilizar dos puntos para introducir definiciones o enumeraciones dentro de la prosa narrativa.
   * Prohibido colocar aclaraciones entre paréntesis dentro del texto. Toda precisión conceptual debe integrarse con comas, conectores lógicos o redacción directa.
2. **Transformación de Historias Ágiles a Prosa Científica:**
   * Nunca emplear terminología de gestión de proyectos como historias de usuario, sprints, épicas o criterios de aceptación en el texto del artículo.
   * Redactar en tiempo formal objetivo y tercera persona, describiendo los componentes como módulos arquitectónicos, algoritmos geométricos, etapas del pipeline y protocolos experimentales.
3. **Consistencia Conceptual del Cerco Virtual Dinámico:**
   * Reiterar siempre la definición institucional aprobada: el cerco virtual es dinámico porque permite al usuario definir y reajustar manualmente los límites del área de interés según los requerimientos de vigilancia de la escena.
4. **Formulación Matemática en LaTeX:**
   * Toda relación numérica, algoritmo de inclusión o métrica debe formularse formalmente mediante bloques matemáticos claros sin explicaciones informales.
