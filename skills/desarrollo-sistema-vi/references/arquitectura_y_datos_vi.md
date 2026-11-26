# Arquitectura, Modelo de Datos e Interfaces del Sistema V.I (Capítulos 1 al 7 de `Requisitos_Sistema_VI`)

Documento de referencia técnica destilado de la especificación oficial **`Requisitos_Sistema_VI`** (Versión V 1.2, Fecha: 26/11/2026, Autores: Farid Hinojoza y Denilson Celi, Google Drive ID: `1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`).

---

## 1. Matriz de Alcance: Funciones Incluidas vs. Excluidas (Capítulo 2 - Tabla 2)

| Módulo del Sistema | Funciones Incluidas | Funciones Excluidas (Prohibido Implementar) |
| :--- | :--- | :--- |
| **Autenticación** | Registro directo de usuarios, inicio de sesión única no recurrente por cuenta y recuperación de clave en 2 pasos por correo. | Jerarquías de permisos, separación por roles, personalización de perfiles y sesiones recurrentes o simultáneas por cuenta. |
| **Monitoreo en Vivo** | Conexión a una cámara en tiempo real con controles de inicio y detención y visualización en vivo de las 8 métricas computacionales (`FPS`, `ms`, `% área`, `% CPU`, `MB RAM`, `% GPU`, `KB/s` y `alertas`). | Retroceso de transmisión en vivo, grabación continua de video, cuadrícula multicámara, control motorizado PTZ y audio. |
| **Modo Evaluación** | Subida de videos `.mp4` de un dataset público, comparación dual (`Con Cerco` vs. `Escena Completa`) de las 8 métricas computacionales y registro del *Ground Truth* en MongoDB con extracción exclusiva en `.json` para el cálculo automatizado de las 4 métricas de efectividad (`Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`). | Subida de formatos distintos a `.mp4` o almacenamiento de archivos de video completos en la base de datos. |
| **Cerco Virtual Dinámico** | Trazado manual en cada interacción de un polígono de mínimo 4 y máximo 6 vértices, reajuste arrastrando esquinas en vivo y limpieza del lienzo. | Almacenamiento de cercos preconfigurados en BD, polígonos fuera del rango de 4 a 6 vértices o múltiples cercos simultáneos. |
| **Detección y Merodeo** | Detección de personas (`class 0`) en CPU y RAM con YOLO, seguimiento de rutas con ByteTrack y análisis por tiempo de estancia y trayectoria recurrente. | Requerimiento de GPU dedicada, entrenamiento desde cero, biometría facial o detección de objetos distintos a personas. |
| **Alertas y Reportes** | Cambio de color del cerco en vivo (Verde, Amarillo, Rojo), captura fotográfica automática `.jpg`, guardado en MongoDB, visor modal y exportación (`.json` para evaluación/Ground Truth). | Envío de alertas externas por aplicaciones de mensajería (WhatsApp/Telegram), correo electrónico de alertas o sirenas físicas. |

---

## 2. Entorno Operativo, 8 Métricas Computacionales y 4 Métricas de Efectividad (Capítulo 3 - Tablas 3, 4 y 5)

### Especificaciones de Entorno (Tabla 3)
* **Cliente (Navegador Web):** Google Chrome, Microsoft Edge o Mozilla Firefox actualizados con soporte para `HTML5 Canvas` y cámara conectada para monitoreo en vivo.
* **Servidor (CPU y RAM):** Contenedor Docker ejecutándose sobre **CPU de mínimo 2 núcleos** y **mínimo 4 GB de memoria RAM**, sin requerir tarjeta gráfica GPU dedicada *(Anotación técnica: la relación operativa de la métrica `% GPU` frente a `RNF-01` queda registrada como nota técnica a considerar para definición en fases posteriores)*.
* **Almacenamiento:** MongoDB en contenedor Docker Compose / servidor del campus universitario.

### Catálogo de las 8 Métricas Computacionales Visualizadas en Ambos Modos (Tabla 4)

| # | Métrica Mostrada | Unidad | Descripción en Monitoreo en Vivo y Modo Evaluación |
| :-: | :--- | :---: | :--- |
| **1** | **Velocidad de Procesamiento** | `FPS` | Cuadros por segundo procesados por el sistema durante el análisis del video. |
| **2** | **Tiempo de Inferencia** | `ms` | Tiempo en milisegundos que tarda el detector y el rastreador en procesar cada fotograma. |
| **3** | **Área Procesada** | `%` | Porcentaje de la imagen cubierto por el cerco de 4 a 6 vértices frente al 100 % del cuadro. |
| **4** | **Uso de Procesador** | `% CPU` | Porcentaje de utilización de la CPU del servidor consumido durante la ejecución (`psutil`). |
| **5** | **Consumo de Memoria** | `MB RAM` | Cantidad de memoria RAM en megabytes empleada por el servidor durante el análisis (`psutil`). |
| **6** | **Conteo de Detección y Alerta** | `Entero` | Número total de peatones rastreados en la zona y cantidad de alertas de merodeo confirmadas. |
| **7** | **Uso de GPU** | `% GPU` | Porcentaje de utilización de la unidad de procesamiento gráfico (GPU) registrado durante el análisis del video (sujeto a anotación técnica respecto a `RNF-01`). |
| **8** | **Ancho de Banda** | `KB/s` | Tasa de transferencia de datos en kilobytes por segundo consumida por el payload del flujo de video procesado y la telemetría entre cliente y servidor. |

### Catálogo de las 4 Métricas de Efectividad Operativa Exclusivas del Modo Evaluación (Tabla 5)

Evaluadas exclusivamente en la modalidad de evaluación experimental sobre un dataset público específico; los datos del *Ground Truth* se registran con cada alerta y evaluación en MongoDB y se extraen exclusivamente en formato `.json` para el cálculo automatizado de:

| # | Métrica Mostrada | Unidad | Descripción en Modo Evaluación (Dataset Público y Extracción `.JSON`) |
| :-: | :--- | :---: | :--- |
| **1** | **Precisión** | `Adimensional` | Proporción de alertas activadas dentro de la zona que corresponden a merodeos reales ($TP$) frente al total de alarmas disparadas ($TP + FP$): $\frac{TP}{TP + FP}$. Indicador directo de reducción de falsas alarmas. |
| **2** | **Sensibilidad (Recall)** | `Adimensional` | Proporción de eventos reales de merodeo anotados en el *Ground Truth* del video detectados efectivamente por el sistema: $\frac{TP}{TP + FN}$. Demuestra si el cerco virtual recortó inadvertidamente a peatones en los bordes. |
| **3** | **Puntaje F1 (F1-score)** | `Adimensional` | Media armónica entre precisión y sensibilidad: $2 \cdot \frac{\text{Precisión} \cdot \text{Sensibilidad}}{\text{Precisión} + \text{Sensibilidad}}$. Penaliza modelos desbalanceados y contrasta escena completa frente a cerco virtual dinámico. |
| **4** | **Exactitud (Accuracy)** | `Adimensional` | Proporción total de clasificaciones correctas (merodeos reales alertados $TP$ y peatones normales ignorados sin alerta $TN$) frente al total de casos del *Ground Truth*: $\frac{TP + TN}{TP + TN + FP + FN}$. |

---

## 3. Arquitectura por Capas, Componentes UML y Stack Tecnológico (Capítulos 4 y 5 - Tabla 5)

### Stack Tecnológico Oficial (Tabla 5)
* **Frontend Web:** HTML5, CSS y JavaScript ES6 nativo.
* **Lienzo Interactivo:** `HTML5 Canvas` (video + trazado en sesión de 4 a 6 vértices).
* **Backend y API:** Python 3.11 + FastAPI (REST + WebSockets).
* **Visión Artificial:** OpenCV + Ultralytics YOLO (inferencia CPU/RAM).
* **Seguimiento y Métricas:** ByteTrack + `psutil`.
* **Seguridad:** `Bcrypt` + `PyJWT` (sesión única no recurrente).
* **Base de Datos:** MongoDB Atlas + `PyMongo`.
* **Despliegue y DevOps:** Docker + Docker Compose, `.env` + `pydantic-settings`, Git + GitHub (`https://github.com/FaridHinojoza/V.I.git`).

### Clases Principales del Servidor (Capítulo 5.2 - Figura 4)
* `GestorSesionUnica`: Administra el login no recurrente con JWT, invalidación de sesión previa mediante `token_sesion_unica` y recuperación de contraseña apoyándose en `RepositorioMongoDBAtlas`.
* `CercoVirtualEnMemoria`: Mantiene durante la interacción activa los 4 a 6 vértices trazados por el usuario sin persistirlos en base de datos.
* `MotorVisionYMerodeo`: Aísla la región del cerco con OpenCV, ejecuta YOLO y ByteTrack sobre CPU/RAM, mide las 6 métricas con `psutil`, evalúa tiempo de permanencia y trayectoria recurrente, actualiza el estado del cerco (Verde $\rightarrow$ Amarillo $\rightarrow$ Rojo) y dispara la captura `.jpg` y guardado automático en `alertas`.
* `EvaluadorExperimentalMP4`: Procesa archivos `.mp4` ejecutando la comparativa dual (`EstrategiaCercoVirtual` vs. `EstrategiaEscenaCompleta`) sobre CPU y RAM, calcula las 6 métricas para cada modo y guarda automáticamente el resultado en la colección `evaluaciones`.

---

## 4. Diseño de Datos y Diccionario de Colecciones en MongoDB Atlas (Capítulo 6 - Tablas 6 a 9)

El sistema utiliza **3 colecciones** de documentos JSON en MongoDB Atlas (no almacena cercos preconfigurados ni archivos de video `.mp4`):

### 4.1. Colección `usuarios` (Tabla 7)
Almacena las credenciales de la cuenta única del sistema, el control de sesión única y el código temporal de recuperación.

| Campo | Tipo de Dato | Descripción |
| :--- | :--- | :--- |
| `_id` | `ObjectId` | Identificador único de la cuenta registrada en el sistema. |
| `usuario` | `String` | Nombre de usuario único utilizado para iniciar la sesión no recurrente. |
| `correo` | `String` | Correo electrónico vinculado a la cuenta única para el envío del código de recuperación. |
| `password_hash` | `String` | Contraseña de la cuenta encriptada de forma segura mediante Bcrypt. |
| `token_sesion_unica` | `String` | Identificador del token activo para garantizar que solo exista una sesión abierta a la vez. |
| `codigo_recuperacion` | `String` | Código temporal generado cuando se solicita restablecer la contraseña. |

### 4.2. Colección `alertas` (Tabla 8)
Registra automáticamente cada evento de merodeo confirmado (estado Rojo) junto con su captura fotográfica en formato `.jpg`.

| Campo | Tipo de Dato | Descripción |
| :--- | :--- | :--- |
| `_id` | `ObjectId` | Identificador único del evento de alerta registrado. |
| `track_id` | `Number` | Identificador asignado por ByteTrack a la persona que activó la alerta. |
| `motivo_alerta` | `String` | Causa de la alerta: exceso de tiempo de permanencia o trayectoria recurrente. |
| `tiempo_estancia_seg` | `Number` | Tiempo total en segundos que la persona permaneció dentro del cerco. |
| `captura_jpg` | `String` | Fotografía de evidencia del incidente codificada en formato comprimido (`.jpg` Base64 / URI) para visualización web. |
| `ground_truth_alerta` | `Object` | Datos del *Ground Truth* del dataset público asociados a la alerta durante las pruebas de evaluación (clasificación `TP`/`FP` y referencia de anotación) para su extracción en formato `.json`. |
| `fecha_evento` | `DateTime` | Fecha y hora exacta en que se confirmó la alerta de merodeo. |

### 4.3. Colección `evaluaciones` (Tabla 10)
Conserva las 8 métricas computacionales comparativas, los datos del *Ground Truth* del dataset público y las 4 métricas de efectividad operativa (`Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`) obtenidas al analizar videos `.mp4` en los modos con cerco virtual y escena completa, para su extracción en formato `.json`.

| Campo | Tipo de Dato | Descripción |
| :--- | :--- | :--- |
| `_id` | `ObjectId` | Identificador único de la prueba ejecutada en la modalidad de evaluación. |
| `usuario_id` | `ObjectId` | Identificador del usuario autenticado que ejecutó la evaluación comparativa. |
| `nombre_video` | `String` | Nombre del archivo de video `.mp4` analizado en la comparación. |
| `porcentaje_area_cerco` | `Number` | Porcentaje del área del fotograma ocupada por el cerco de 4 a 6 vértices frente al cuadro total. |
| `fps_con_cerco` | `Number` | Cuadros por segundo promedio alcanzados procesando únicamente la región del cerco. |
| `fps_escena_completa` | `Number` | Cuadros por segundo promedio alcanzados procesando el video completo sin recorte. |
| `inferencia_ms_con_cerco` | `Number` | Tiempo de respuesta promedio en milisegundos por fotograma aplicando el cerco virtual. |
| `inferencia_ms_escena_completa` | `Number` | Tiempo de respuesta promedio en milisegundos por fotograma analizando toda la escena. |
| `cpu_pct_con_cerco` | `Number` | Porcentaje promedio de uso de procesador CPU medido en el modo con cerco virtual. |
| `cpu_pct_escena_completa` | `Number` | Porcentaje promedio de uso de procesador CPU medido en el modo de escena completa. |
| `ram_mb_con_cerco` | `Number` | Consumo promedio de memoria RAM en megabytes registrado en el modo con cerco virtual. |
| `ram_mb_escena_completa` | `Number` | Consumo promedio de memoria RAM en megabytes registrado en el modo de escena completa. |
| `detecciones_con_cerco` | `Number` | Cantidad de peatones rastreados dentro de la zona activa en el modo con cerco. |
| `detecciones_escena_completa` | `Number` | Cantidad de peatones rastreados en todo el encuadre en el modo de escena completa. |
| `alertas_con_cerco` | `Number` | Total de eventos de merodeo identificados al procesar con el cerco virtual. |
| `alertas_escena_completa` | `Number` | Total de eventos de merodeo identificados al procesar la escena completa. |
| `gpu_pct_con_cerco` | `Number` | Porcentaje promedio de utilización de GPU medido en el modo con cerco virtual. |
| `gpu_pct_escena_completa` | `Number` | Porcentaje promedio de utilización de GPU medido en el modo de escena completa. |
| `ancho_banda_kbs_con_cerco` | `Number` | Tasa promedio de transferencia de datos en `KB/s` registrada para el payload en el modo con cerco virtual. |
| `ancho_banda_kbs_escena_completa` | `Number` | Tasa promedio de transferencia de datos en `KB/s` registrada para el payload en el modo de escena completa. |
| `ground_truth_dataset` | `Object` | Registro del *Ground Truth* del dataset público en el video evaluado (positivos reales, negativos reales y conteos $TP, FP, FN, TN$ en ambos modos) extraíble en formato `.json`. |
| `precision_con_cerco` | `Number` | Valor de Precisión ($TP / (TP + FP)$) obtenido en el modo con cerco virtual. |
| `precision_escena_completa` | `Number` | Valor de Precisión ($TP / (TP + FP)$) obtenido en el modo de escena completa. |
| `sensibilidad_con_cerco` | `Number` | Valor de Sensibilidad o Recall ($TP / (TP + FN)$) obtenido en el modo con cerco virtual. |
| `sensibilidad_escena_completa` | `Number` | Valor de Sensibilidad o Recall ($TP / (TP + FN)$) obtenido en el modo de escena completa. |
| `f1_score_con_cerco` | `Number` | Puntaje F1 (media armónica entre precisión y sensibilidad) obtenido en el modo con cerco virtual. |
| `f1_score_escena_completa` | `Number` | Puntaje F1 (media armónica entre precisión y sensibilidad) obtenido en el modo de escena completa. |
| `exactitud_con_cerco` | `Number` | Valor de Exactitud o Accuracy ($(TP + TN) / (TP + TN + FP + FN)$) obtenido en el modo con cerco virtual. |
| `exactitud_escena_completa` | `Number` | Valor de Exactitud o Accuracy ($(TP + TN) / (TP + TN + FP + FN)$) obtenido en el modo de escena completa. |
| `fecha_evaluacion` | `DateTime` | Fecha y hora en que se finalizó la prueba comparativa. |

---

## 5. Catálogo de Pantallas, Estados e Interfaces del Servidor (Capítulo 7 - Tablas 10 y 11)

### 5.1. Pantallas y Estados de la Interfaz Web (Tabla 10)

| Pantalla o Estado | Botones de la Interfaz | Comportamiento y Destino en el Sistema |
| :--- | :--- | :--- |
| **1. Inicio de Sesión Única (Figura 8)** | `Iniciar Sesión Única`, `¿Olvidó su Contraseña?` | Valida la sesión única hacia Monitoreo en Vivo (Figura 10) o abre Recuperación (Figura 9). |
| **2. Recuperar Clave (Figura 9)** | `Enviar Código`, `Actualizar Contraseña`, `Cancelar` | Envía el código al correo en el paso 1, actualiza la clave en BD en el paso 2 y regresa a Inicio de Sesión (Figura 8). |
| **3. Monitoreo: Trazado (Figura 10)** | `Iniciar/Detener Cámara`, `Dibujar Cerco (4 a 6)`, `Limpiar Cerco` | Conecta la cámara en tiempo real y permite definir en la sesión actual un polígono de entre 4 y 6 vértices. |
| **4. Monitoreo: Vigilancia (Figura 11)** | `Aplicar Umbrales en Vivo`, `Ver Captura Ampliada .JPG` | Muestra las 6 métricas en vivo, permite ajustar deslizadores en caliente, registra alertas automáticamente en BD y abre el visor modal (Figura 12). |
| **5. Visor Modal de Foto (Figura 12)** | `Descargar Imagen .JPG`, `Cerrar Vista Previa` | Ventana emergente centrada que muestra la fotografía `.jpg` ampliada del instante del merodeo y sus metadatos. |
| **6. Evaluación: Paso 1 (Figura 13)** | `Seleccionar Archivo .MP4`, `Limpiar Cerco`, `Ejecutar Comparativa Dual` | Carga el video `.mp4`, muestra el primer fotograma, exige trazar de 4 a 6 vértices en la sesión antes de habilitar el botón y lanza el análisis hacia la Figura 14. |
| **7. Evaluación: Paso 2 (Figura 14)** | `Ver Con Cerco`, `Ver Escena Completa`, `Descargar .CSV / .JSON` | Muestra la tabla comparativa con las 6 métricas en ambos modos, guarda automáticamente en `evaluaciones` y permite exportar resultados. |
| **8. Historial y Reportes (Figura 15)** | `Aplicar Filtro`, `Mostrar Foto en Visor`, `Exportar .CSV / .JSON` | Filtra eventos históricos por motivo de alerta, carga la captura `.jpg` en el visor lateral o modal y descarga reportes en `.csv` o `.json`. |

### 5.2. Rutas REST y Canales WebSocket Oficiales (Tabla 11)

| Ruta o Canal | Método / Protocolo | Propósito en el Sistema |
| :--- | :---: | :--- |
| `/api/auth/login` | `POST / HTTP` | Validar credenciales del usuario único y generar el token JWT de sesión única no recurrente. |
| `/api/auth/logout` | `POST / HTTP` | Cerrar la sesión única activa liberando el acceso del sistema. |
| `/api/auth/recuperar` | `POST / HTTP` | Generar el código temporal de recuperación y actualizar la contraseña en la base de datos. |
| `/ws/monitoreo` | `WebSocket` | Recibir el cerco de 4 a 6 vértices y umbrales de la sesión, y transmitir el video procesado, las 6 métricas y las alertas en vivo. |
| `/api/evaluacion/mp4` | `POST / HTTP` | Subir el video `.mp4`, ejecutar la comparativa dual en CPU y RAM y guardar las 6 métricas en la colección `evaluaciones`. |
| `/api/alertas` | `GET / HTTP` | Consultar el listado histórico de alertas registradas (con filtro opcional por motivo) y sus capturas fotográficas `.jpg`. |
| `/api/reportes/exportar` | `GET / HTTP` | Descargar los registros de alertas y métricas de evaluación en formato `.csv` o `.json`. |

---

## 6. Herramientas DevOps y Elección de Modelos (Capítulos 11 y 12)

### 6.1. Herramientas DevOps (Capítulo 11)
* **Contenerización y Reproducibilidad:** `Docker` y `Docker Compose` (`Dockerfile` + `docker-compose.yml`) para garantizar paridad entre entornos Windows y Linux.
* **Gestión de Dependencias:** `uv` o `pip` con `requirements.txt` pineado / `venv`.
* **Control de Versiones:** `Git + GitHub` con protección de `main` mediante Pull Requests y `.gitignore` estricto.
* **Gestión de Secretos:** `.env` + `pydantic-settings` (URI de MongoDB, credenciales RTSP y claves de configuración).

### 6.2. Elección de Modelos de Visión Artificial (Capítulo 12)
* **Detector Elegido — YOLOv11 (`m` / `s` según capacidad del servidor):** Seleccionado frente a YOLOv12 (mayor consumo de memoria y menor FPS en CPU por capas de atención) y YOLOX-S (brecha en objetos pequeños), gracias a su eficiencia computacional, atención espacial paralela para peatones lejanos/baja escala, generalización en COCO sin *fine-tuning* e integración directa en `ultralytics`.
* **Rastreador Elegido — ByteTrack:** Seleccionado frente a OC-SORT por su asociación en dos pasadas (IoU + filtro de Kalman sin redes ReID) y su integración nativa en la tubería de `ultralytics`.
