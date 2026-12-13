# Bitácora Técnica de Desarrollo y Fuente de Verdad para la Metodología del Artículo Científico

Este documento constituye la **fuente oficial destilada de ingeniería, desarrollo algorítmico y diseño experimental** para la redacción de la sección de **Desarrollo / Metodología del Sistema** del artículo científico de la Universidad de las Fuerzas Armadas ESPE. Sincroniza dinámicamente el progreso real de la aplicación de software a partir de los documentos activos en Google Docs y el repositorio oficial del sistema.

---

## 1. Metadatos de la Fuente y Acceso en Google Docs

| Parámetro | Detalle Oficial |
| --- | --- |
| **Documento en Google Docs** | `DesarrolloHistoriasUsuario` |
| **Google Drive Document ID** | `1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs` |
| **Enlace Web de Consulta** | [https://docs.google.com/document/d/1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs/edit](https://docs.google.com/document/d/1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs/edit) |
| **Comando CLI de Sincronización** | `gdocs readonly read 1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs --comments=false` |
| **Repositorio de Código Fuente** | [https://github.com/FaridHinojoza/V.I.git](https://github.com/FaridHinojoza/V.I.git) |
| **Especificación Base de Requisitos** | `Requisitos_Sistema_VI` V 1.2 - 26/11/2026 (`1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`) |
| **Estado del Desarrollo al 10/12/2026** | Historias US-01 a US-11, EXT-01 y refinamiento de merodeo Zhang et al. (2023) implementadas y probadas (100 %; 173 pruebas unitarias/integrales en verde en contenedor Docker) |

---

## 2. Matriz de Progreso y Trazabilidad de Historias de Usuario (US-01 a US-11)

| Código | Épica | Historia de Usuario | Requisitos Asociados | Caso de Prueba | Estado en el Software | Rol en la Redacción del Artículo |
| :---: | :---: | --- | :---: | :---: | :---: | --- |
| **US-01** | EP-01 | Autenticación con sesión única no recurrente por cuenta y recuperación de contraseña en dos pasos. | RF-01, RF-02, RNF-03, RNF-08 | CP-01 | **Implementada e Integrada** | Módulo de seguridad, control de acceso y aislamiento de sesión en la arquitectura. |
| **US-02** | EP-01 | Conexión de cámara en tiempo real (WebRTC local y flujo IP RTSP/TCP) con controles de inicio y detención. | RF-03, RNF-01, RNF-08 | CP-02 | **Implementada e Integrada** | Subsistema de adquisición continua de flujo de video en vivo y canal asíncrono por WebSockets. |
| **US-03** | EP-01 | Delimitación interactiva de cerco virtual en memoria de cuatro a seis vértices sobre HTML5 Canvas. | RF-04, RF-05, RF-06, RNF-04, RNF-05 | CP-03 | **Implementada e Integrada** | **Núcleo de la contribución**: Formulación matemática poligonal, Shoelace, Ray-Casting y dinamismo manual. |
| **US-04** | EP-02 | Inferencia YOLOv11 sobre CPU y memoria RAM aislando el área del cerco virtual sin recortar personas. | RF-07, RNF-01, RNF-02, RNF-04 | CP-04 | **Implementada e Integrada** | **Etapa pre-inferencia implementada**: Padding asimétrico superior, escalado dinámico `imgsz` múltiplo de 32 y filtrado exacto Ray-Casting. |
| **US-05** | EP-02 | Seguimiento continuo de peatones con ByteTrack y telemetría de las ocho métricas computacionales (V 1.2). | RF-08, RF-11, RNF-01 | CP-04 | **Implementada e Integrada** | Rastreador ByteTrack (Kalman 8D en coordenadas globales `[0..1]`, 2 pasadas) y telemetría en vivo de las 8 métricas computacionales (`FPS`, `ms`, `% área`, `% CPU`, `MB RAM`, `% GPU`, `KB/s`, `peatones/alertas`). |
| **US-06** | EP-03 | Motor de merodeo por tiempo de permanencia acumulado y trayectorias recurrentes (criterio Zhang et al., 2023). | RF-09, RNF-01 | CP-05 | **Implementada e Integrada** | Modelo algorítmico espacio-temporal de merodeo en $O(1)$ por pista (permanencia con tolerancia a oclusión de 3.0 s + *deadband*, distancia acumulada $D_W, D_H$ escalada al cerco y cambios angulares ponderados $>90^\circ/+1$ y $>160^\circ/+2$). |
| **US-07** | EP-03 | Deslizadores de umbrales en vivo sin reiniciar video y máquina de estados finitos del cerco. | RF-10, RF-12 | CP-05 | **Implementada e Integrada** | Dinamismo de umbrales en caliente (`5..300 s`, valor inicial `15 s`; sensibilidad Baja `[2.5×, >8]`, Media `[1.5×, >4]`, Alta `[1.0×, >2]`) y máquina de estados Verde, Amarillo y Rojo sin perder pistas ni flujo RTSP. |
| **US-08** | EP-03 | Captura automática de evidencia visual en formato JPEG y almacenamiento en MongoDB local con visor modal ampliado. | RF-13, RF-14, RNF-07 | CP-06 | **Implementada e Integrada** | Subsistema de generación de evidencia `.jpg` anotada en CPU, registro por `usuario_id` en MongoDB local y visor modal con descarga directa. |
| **US-09** | EP-04 | Modo de evaluación experimental para archivos MP4 con comparativa dual de 8 métricas computacionales y registro de *Ground Truth* en `.json`. | RF-15, RNF-06, RNF-07 | CP-07 | **Implementada e Integrada** | **Metodología experimental implementada**: Comparativa controlada Con Cerco Virtual frente a Escena Completa sobre CPU/RAM con *Ground Truth* y exportación `.json`. |
| **US-10** | EP-04 | Historial de alertas con filtros, descarga de reportes estructurados en JSON y despliegue Docker Compose. | RF-16, RNF-08 | CP-08 | **Implementada e Integrada** | Consolidación de historial filtrado, exportación `.json`/`.csv` y reproducibilidad en contenedor Docker Compose. |
| **US-11** | EP-02 | Registro directo de usuarios sin jerarquía de roles, propiedad por `usuario_id` y servicio SMTP. | RF-17, RNF-03, RNF-08 | CP-09 | **Implementada e Integrada** | Aislamiento multi-investigador sin roles jerárquicos sobre MongoDB local en Docker Compose. |

---

## 3. Fundamentos Matemáticos y Algorítmicos Implementados para la Sección Metodológica

### 3.1. Formulación Geométrica del Cerco Virtual Dinámico (US-03)
El cerco virtual se modela como un polígono bidimensional convexo o cóncavo simple en memoria volátil compuesto por una secuencia ordenada de $N$ vértices definidos y reajustados manualmente por el operador en cada interacción:

$$V = \{(x_1, y_1), (x_2, y_2), \dots, (x_N, y_N)\}, \quad \text{con } 4 \le N \le 6$$

Cada coordenada $(x_i, y_i) \in [0.0, 1.0] \times [0.0, 1.0]$ se encuentra normalizada con respecto al ancho $W$ y alto $H$ del cuadro de video, asegurando invariancia geométrica frente a la resolución de captura o de visualización, e impidiendo colapsos degenerados con vértices consecutivos duplicados.

### 3.2. Superficie y Porcentaje de Área Ocupada mediante la Fórmula de Gauss / Shoelace (US-03)
El cálculo de la superficie espacial acotada por el cerco virtual dentro del fotograma se determina aplicando la fórmula del agrimensor de Gauss:

$$A = \frac{1}{2} \left| \sum_{i=1}^{N} (x_i y_{i+1} - x_{i+1} y_i) \right|, \quad \text{con } (x_{N+1}, y_{N+1}) = (x_1, y_1)$$

El porcentaje de cobertura espacial respecto a la escena completa se calcula de manera directa como:

$$\text{Área Procesada (\%)} = A \times 100$$

Esta métrica constituye el parámetro de reducción dimensional que correlaciona de forma analítica el área evaluada con la disminución del costo computacional de la inferencia en procesador.

### 3.3. Aislamiento Espacial Pre-Inferencia con Margen Asimétrico y Escalado Dinámico de Resolución (US-04, RF-07, RNF-02)
A diferencia de los trabajos que ejecutan la detección sobre el fotograma completo y aplican polígonos únicamente como filtro posterior al rastreo, la arquitectura implementada en `EstrategiaCercoVirtual` aísla la región de interés antes de invocar la red convolucional sobre CPU y memoria RAM:

1. **Caja envolvente mínima del polígono:** A partir de los vértices de $V$, se extraen los extremos normalizados:
   $$x_{\min} = \min_{1 \le i \le N} x_i, \quad y_{\min} = \min_{1 \le i \le N} y_i, \quad x_{\max} = \max_{1 \le i \le N} x_i, \quad y_{\max} = \max_{1 \le i \le N} y_i$$
2. **Expansión asimétrica para preservación de silueta humana (`RNF-02`):** Con un margen base $\delta = 0.15$, se aplica una expansión superior reforzada $\delta_{\text{sup}} = \max(1.5\delta, 0.18)$ destinada a conservar íntegramente cabeza, hombros y torso de los peatones cuyos pies pisan cerca del borde superior del polígono:
   $$\text{ROI} = \big[\max(0, x_{\min} - \delta),\; \max(0, y_{\min} - \delta_{\text{sup}}),\; \min(1, x_{\max} + \delta),\; \min(1, y_{\max} + \delta)\big]$$
3. **Escalado dinámico de resolución a múltiplos de 32 en CPU (`RF-07`):** En lugar de reescalar rígidamente cada recorte a $640 \times 640$ píxeles, el tamaño de entrada de la red se ajusta dinámicamente al múltiplo de 32 inmediatamente superior a la dimensión mayor en píxeles del subfotograma recortado $(w_{\text{roi}}, h_{\text{roi}})$, acotado en el intervalo $[160, 640]$:
   $$\text{imgsz} = \min\!\left(640,\; \max\!\left(160,\; 32 \cdot \left\lceil \frac{\max(w_{\text{roi}}, h_{\text{roi}})}{32} \right\rceil\right)\right)$$
   Esto reduce directamente las operaciones en coma flotante sobre CPU cuando el cerco abarca una fracción acotada de la escena.
4. **Inferencia exclusiva de clase peatonal en CPU (`RNF-01`):** El adaptador `DetectorYOLOCPU` ejecuta YOLOv11 sobre un grupo dedicado de dos hilos en CPU con `Torch +cpu`, restringiendo la inferencia a la categoría humana `class 0` del conjunto COCO con umbral de confianza por defecto de $0.35$. En validación empírica dentro del contenedor Docker sobre CPU sin aceleración CUDA, un cerco equivalente al $25.0\,\%$ del fotograma operó con $\text{imgsz} = 512$ alcanzando una latencia de inferencia en caliente de $78.02\text{ ms}$.

### 3.4. Reproyección Afín y Filtrado Exacto por Cruce de Rayos (US-03, US-04)
Las cajas detectadas en el sistema coordenado local del subfotograma recortado se reproyectan mediante transformación afín al espacio global normalizado $[0.0, 1.0]^2$. Para descartar peatones externos que hayan ingresado únicamente dentro del margen rectangular de seguridad de la caja envolvente pero fuera de la geometría poligonal, se evalúa el punto de apoyo plantar $p_{\text{pies}} = \left(\frac{x_1 + x_2}{2}, y_2\right)$ y el centroide mediante el algoritmo de cruce de rayos fundamentado en el teorema de la curva de Jordan:

$$\text{Inclusión}(x_p, y_p) = \begin{cases} \text{Verdadero}, & \text{si } K \equiv 1 \pmod 2 \\ \text{Falso}, & \text{si } K \equiv 0 \pmod 2 \end{cases}$$

Donde $K$ contabiliza las intersecciones de una semirrecta horizontal hacia el infinito positivo con las $N$ aristas del polígono en complejidad lineal $O(N)$ con $N \le 6$.

### 3.5. Justificación Técnica de Selección de Modelos (Capítulo 12 de Requisitos V 1.1)
* **Elección del detector YOLOv11 frente a YOLOv12 y YOLOX:** Se seleccionó YOLOv11 en variantes ligeras a medianas según la capacidad del procesador frente a YOLOv12 —cuyas capas centradas en atención incrementan la demanda de memoria y reducen la velocidad en CPU con tamaño de lote unitario— y frente a YOLOX-S —que presenta mayor brecha de precisión promedio en peatones lejanos o de baja escala—. YOLOv11 incorpora atención espacial paralela favorable ante oclusiones parciales, mantiene puntajes de confianza estables que evitan cambios espurios de identidad y se integra de forma nativa con pesos COCO sin requerir ajuste fino por cámara.
* **Elección del rastreador ByteTrack frente a OC-SORT:** Se adoptó ByteTrack por su asociación cinemática en dos etapas basada en intersección sobre unión y filtro de Kalman que rescata detecciones verdaderas de baja confianza durante oclusiones parciales prescindiendo de redes pesadas de reidentificación visual, ofreciendo integración nativa directa en la tubería de seguimiento de Ultralytics.

### 3.6. Seguimiento Cinemático ByteTrack y Detección Geométrica de Merodeo (US-05, US-06, US-07)
* **Seguimiento en Coordenadas Globales (`RastreadorByteTrack` — US-05):** Emplea un filtro de Kalman de ocho dimensiones `[cx, cy, w, h, vx, vy, vw, vh]` sobre coordenadas reproyectadas en `[0, 1]` con asociación bipartita en dos pasadas (confianza alta $\ge 0.35$ y recuperación en segunda pasada $0.15 \le \text{conf} < 0.35$), preservando la continuidad de identidad (`track_id`) incluso cuando el operador arrastra vértices del cerco en vivo.
* **Detección Tridimensional de Merodeo — Criterio de Zhang et al. (2023) (`AnalizadorTrayectoriaRecurrente` — US-06 y Refinamiento 10/12/2026):** Reemplaza el esquema previo de rectitud y grilla por el algoritmo discriminante de Zhang et al. (2023) en complejidad $O(1)$ en tiempo y memoria RAM por pista (`_EstadoPistaZhang`). Aplica filtro espacial *deadband* (`dist_min_paso`) contra *jitter* en peatones inmóviles, acumula el desplazamiento horizontal y vertical $(D_W, D_H)$ con umbrales escalados al *bounding box* del cerco ($D_{\text{th}, W} = k_D \cdot W_{\text{cerco}}$, $D_{\text{th}, H} = k_D \cdot H_{\text{cerco}}$) y calcula cambios angulares ponderados mediante producto escalar normalizado con tolerancia flotante de $10^{-9}$ ($> 90^\circ$ suma $+1$ y $> 160^\circ$ suma $+2$ en $N_{\text{angle}}$). Confirma trayectoria recurrente únicamente bajo la regla combinada $(D_W > D_{\text{th}, W} \lor D_H > D_{\text{th}, H}) \land (N_{\text{angle}} > N_{\text{th}})$, diferenciando tres perfiles calibrados: `Baja` (`2.5×`, `> 8`), `Media` (`1.5×`, `> 4`, canónico de Zhang et al.) y `Alta` (`1.0×`, `> 2`).
* **Evaluación de Permanencia y Umbrales en Caliente (`EvaluadorMerodeo` — US-06, US-07):** Acumula `tiempo_estancia_seg` con tolerancia ante oclusiones breves de $3.0\text{ s}$, permite actualizar atómicamente en vivo el umbral de permanencia ($5\text{ s}$ a $300\text{ s}$, valor inicial $15\text{ s}$) y la sensibilidad de trayectoria sin reiniciar el flujo de video ni perder pistas activas, muestra el indicador compacto $\angle\langle\text{puntaje\_angular}\rangle$ sobre la etiqueta del peatón en Canvas y gobierna la máquina de estados finitos de tres niveles cromáticos del cerco:
  * **Estado Normal en color verde:** Cerco activo cerrado de cuatro a seis vértices sin peatones en condición sospechosa.
  * **Estado en Observación en color amarillo:** Uno o más peatones incluidos dentro del polígono cuyos tiempos de estancia o desplazamiento satisfacen $0 < t \le t_{\text{umbral}}$.
  * **Estado de Alerta Confirmada en color rojo:** La permanencia acumulada de un mismo identificador supera el umbral configurado $t > t_{\text{umbral}}$ o se verifica una trayectoria recurrente, disparando el conteo deduplicado de alertas, la generación de evidencia fotográfica JPEG anotada en CPU (`captura_alerta.py`) y su persistencia automática en MongoDB local vinculada a `usuario_id` (`servicio_alertas.py`, US-08).

### 3.7. Evidencia Fotográfica Automática en CPU y Banco Experimental Dual MP4 (US-08, US-09)
* **Generación y Persistencia de Evidencia Visual (`captura_alerta.py` y `servicio_alertas.py` — US-08):** Al confirmarse un nuevo episodio de merodeo en estado rojo, el servidor anota en CPU el polígono del cerco en rojo, la caja delimitadora con etiqueta `ID #XX | X.X s` y la trayectoria recorrida mediante OpenCV, comprime el fotograma a formato JPEG Base64 y lo almacena automáticamente en la colección `alertas` de MongoDB local vinculado a `usuario_id`, habilitando consulta autenticada aislada (`GET /api/alertas`, `GET /api/alertas/{id}`) y descarga local como `alerta_idXX_DD-MM-YYYY.jpg`.
* **Evaluación Experimental Dual Controlada (`EvaluadorExperimentalMP4` — US-09):** Valida extensión y cabecera ISO BMFF `.mp4` (`RNF-06`), procesa de forma efímera el video sin almacenarlo en base de datos (`RNF-07`) y ejecuta dos pasadas aisladas sobre CPU y RAM (`EstrategiaCercoVirtual` frente a `EstrategiaEscenaCompleta` con ByteTrack y `EvaluadorMerodeo`), midiendo las ocho métricas computacionales, persistiendo el registro comparativo y los eventos de *Ground Truth* en la colección `evaluaciones` y habilitando exportación estructurada en formato `.json`.

---

## 4. Telemetría Operativa, Métricas de Efectividad y Evaluación Experimental Dual (Capítulo 3.2 V 1.2 y US-09)

### 4.1. Ocho Métricas Computacionales Operativas en Tiempo Real (RF-11, Tabla 4 V 1.2)
1. **Velocidad de Procesamiento en FPS:** Tasa efectiva de cuadros procesados por segundo con suavizado exponencial EMA ($\alpha = 0.25$).
2. **Tiempo de Inferencia en milisegundos:** Latencia por fotograma sumando detector YOLOv11 y rastreador ByteTrack.
3. **Área Procesada en porcentaje:** Proporción del cuadro cubierta por el polígono de cuatro a seis vértices frente al total de la imagen.
4. **Uso de Procesador en porcentaje de CPU:** Carga normalizada del proceso servidor medida mediante `psutil`.
5. **Consumo de Memoria en megabytes de RAM:** Memoria residente RSS demandada por el proceso servidor.
6. **Conteo Peatonal y Alertas en valores enteros:** Individuos rastreados dentro de la zona activa y eventos de merodeo confirmados deduplicados.
7. **Uso de GPU en porcentaje de GPU:** Porcentaje de utilización de la unidad gráfica (`0.0 %` en operación CPU bajo `RNF-01`, sujeto a anotación técnica).
8. **Ancho de Banda en KB/s:** Tasa de transferencia en kilobytes por segundo medida sobre ventana móvil de $2.0\text{ s}$ para el payload real de video procesado y telemetría.

### 4.2. Cuatro Métricas de Efectividad Operativa Exclusivas del Modo Evaluación (Tabla 5 de Requisitos V 1.2)
Evaluadas exclusivamente en el Modo Evaluación (`.mp4`) sobre datasets públicos con registro de *Ground Truth* en MongoDB y extracción en formato `.json`:
1. **Precisión adimensional:** $\frac{TP}{TP + FP}$, cuantificando la reducción de falsas alarmas.
2. **Sensibilidad o Recall adimensional:** $\frac{TP}{TP + FN}$, verificando que el margen asimétrico del cerco virtual no ampute ni omita peatones en los bordes de la región de interés.
3. **Puntaje F1 adimensional:** $2 \cdot \frac{\text{Precisión} \cdot \text{Sensibilidad}}{\text{Precisión} + \text{Sensibilidad}}$, contrastando equilibradamente escena completa frente a cerco virtual dinámico.
4. **Exactitud o Accuracy adimensional:** $\frac{TP + TN}{TP + TN + FP + FN}$, midiendo la proporción global de clasificaciones correctas sobre el conjunto evaluado.

### 4.3. Diseño Experimental Dual sobre Secuencias MP4 y Adquisición Dual en Vivo
* **Adquisición en vivo (`US-02` e integración RTSP):** Soporta tanto dispositivos locales mediante WebRTC como cámaras IP en red mediante flujo RTSP sobre transporte TCP sin búfer para evitar pérdida de fotogramas clave en entornos contenerizados.
* **Banco de pruebas experimental (`US-09`):** Ejecuta secuencias controladas en formato MP4 comparando la condición de control de escena completa al cien por ciento frente a la condición experimental con cerco virtual dinámico de cuatro a seis vértices, registrando series estructuradas exportables en CSV y JSON.

---

## 5. Guía de Redacción Académica para la Sección de Desarrollo del Manuscrito

1. **Cumplimiento Inviolable de las Reglas de Estilo ESPE:**
   * Cero uso de emoticones o símbolos informales en todo el documento y respuestas.
   * Prohibido utilizar dos puntos para introducir definiciones o enumeraciones dentro de la prosa narrativa.
   * Prohibido colocar aclaraciones entre paréntesis dentro del texto narrativo. Toda precisión conceptual debe integrarse con comas, conectores lógicos o redacción directa.
2. **Transformación de Historias Ágiles a Prosa Científica:**
   * Nunca emplear terminología de gestión de software como historias de usuario, sprints, épicas, pantallas HTML o criterios de aceptación dentro del manuscrito académico.
   * Redactar en tercera persona objetiva describiendo subsistemas arquitectónicos, operadores geométricos, etapas del flujo algorítmico y protocolos experimentales.
3. **Consistencia Conceptual del Cerco Virtual Dinámico:**
   * Mantener invariablemente que el cerco virtual es dinámico porque permite al usuario definir y reajustar manualmente los límites del área de interés según los requerimientos de vigilancia de la escena.
