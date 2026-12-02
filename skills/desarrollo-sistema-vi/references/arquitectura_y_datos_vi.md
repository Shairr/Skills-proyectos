# Arquitectura, Modelo de Datos e Interfaces del Sistema V.I (Capítulos 1 al 7, 11 y 12 de `Requisitos_Sistema_VI`)

Documento de referencia técnica destilado de la especificación oficial **`Requisitos_Sistema_VI`** (Versión V 1.2, Fecha: 26/11/2026, Autores: Farid Hinojoza y Denilson Celi, Google Drive ID: `1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`).

---

## 1. Matriz de Alcance: Funciones Incluidas vs. Excluidas (Capítulo 2 - Tabla 2)

| Módulo del Sistema | Funciones Incluidas | Funciones Excluidas (Prohibido Implementar) |
| :--- | :--- | :--- |
| **Autenticación** | Registro directo de usuarios, inicio de sesión única no recurrente por cuenta y recuperación de clave en 2 pasos por correo SMTP. | Jerarquías de permisos, separación por roles, personalización de perfiles y sesiones recurrentes o simultáneas por cuenta. |
| **Monitoreo en Vivo** | Conexión a una cámara en tiempo real (WebRTC local o flujo IP RTSP/HTTP sobre TCP) con controles de inicio/detención y visualización en vivo de las 8 métricas computacionales (`FPS`, `ms`, `% área`, `% CPU`, `MB RAM`, `% GPU`, `KB/s` y `alertas`). | Retroceso de transmisión en vivo, grabación continua de video, cuadrícula multicámara, control motorizado PTZ y procesamiento de audio. |
| **Modo Evaluación** | Subida de videos `.mp4` de un dataset público, comparación dual (`Con Cerco` vs. `Escena Completa`) de las 8 métricas computacionales y registro del *Ground Truth* en MongoDB con extracción exclusiva en `.json` para el cálculo automatizado de las 4 métricas de efectividad (`Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`). | Subida de formatos distintos a `.mp4` o almacenamiento de archivos de video completos en la base de datos. |
| **Cerco Virtual Dinámico** | Trazado manual en cada interacción de un polígono de mínimo 4 y máximo 6 vértices, reajuste arrastrando esquinas en vivo y limpieza del lienzo. | Almacenamiento de cercos preconfigurados en BD, polígonos fuera del rango de 4 a 6 vértices o múltiples cercos simultáneos. |
| **Detección y Merodeo** | Detección de personas (`class 0`) en CPU y RAM con YOLOv11, seguimiento de rutas con ByteTrack y análisis por tiempo de estancia y trayectoria recurrente (sin conteo de giros bruscos). | Requerimiento de GPU dedicada, entrenamiento desde cero, biometría facial, conteo de giros bruscos o detección de objetos distintos a personas. |
| **Alertas y Reportes** | Cambio de color del cerco en vivo (Verde, Amarillo, Rojo), captura fotográfica automática `.jpg`, guardado en MongoDB local asociado al usuario, visor modal y exportación (`.csv` / `.json`, con `.json` exclusivo para evaluación/Ground Truth). | Envío de alertas externas por aplicaciones de mensajería (WhatsApp/Telegram), correo electrónico de alertas o sirenas físicas. |

---

## 2. Entorno Operativo, 8 Métricas Computacionales y 4 Métricas de Efectividad (Capítulo 3 - Tablas 3, 4 y 5)

### Especificaciones de Entorno (Tabla 3)
* **Cliente (Navegador Web):** Google Chrome, Microsoft Edge o Mozilla Firefox actualizados con soporte para `HTML5 Canvas` y cámara conectada o acceso a red local/campus para monitoreo en vivo.
* **Servidor (CPU y RAM):** Contenedor Docker ejecutándose sobre **CPU de mínimo 2 núcleos** y **mínimo 4 GB de memoria RAM**, sin requerir tarjeta gráfica GPU dedicada *(Anotación técnica: la relación operativa de la métrica `% GPU` frente a `RNF-01` queda registrada como nota técnica a considerar para definición en fases posteriores; en CPU reporta `0.0 %`)*.
* **Almacenamiento:** Servicio local de base de datos **MongoDB en Docker Compose** dentro del servidor del campus universitario para registrar cuentas de usuario, historial de alertas por usuario, capturas `.jpg` y evaluaciones.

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

## 3. Arquitectura por Capas, Componentes UML y Stack Tecnológico (Capítulos 4 y 5)

### Stack Tecnológico Oficial
* **Frontend Web:** HTML5, CSS3 y JavaScript ES6 nativo (`cerco_canvas.js`, `umbrales_panel.js`, `monitoreo.js`, `login.js`, `registro.js`, `recuperar.js`, `common.js`).
* **Lienzo Interactivo:** `HTML5 Canvas` (video + trazado en sesión de 4 a 6 vértices + superposición de cajas YOLO, rutas ByteTrack y semáforo Verde/Amarillo/Rojo).
* **Backend y API:** Python 3.11 + FastAPI (REST + WebSockets + `ThreadPoolExecutor` dedicado en CPU).
* **Visión Artificial:** `opencv-python-headless` + `ultralytics` YOLOv11 (`device="cpu"`, `classes=[0]`, `Torch +cpu`).
* **Adquisición de Video en Vivo:** Cámara local WebRTC (`getUserMedia`) y cámara IP de red RTSP/HTTP (`CapturadorRTSP` con FFmpeg sobre TCP).
* **Seguimiento y Métricas:** `RastreadorByteTrack` (Kalman 8D + asociación en 2 pasadas sobre coordenadas globales `[0..1]`) + `MonitorTelemetriaProceso` (`psutil`, EMA FPS, ventana móvil `KB/s`, sonda `% GPU`).
* **Seguridad y Correo:** `bcrypt` (12 rondas) + `PyJWT` (HMAC-SHA256, sesión única no recurrente por cuenta) + `smtplib` (STARTTLS 587 / SSL 465).
* **Base de Datos:** MongoDB local en Docker Compose + `PyMongo`.
* **Despliegue y DevOps:** Docker + Docker Compose en el servidor del campus universitario, `.env` + `pydantic-settings`, Git + GitHub (`https://github.com/FaridHinojoza/V.I.git`).

### Clases Principales del Servidor (Capítulo 5.2 - Figura 4 e Implementación Limpia)
* `GestorSesionUnica`: Administra el registro directo de nuevos usuarios sin roles, el login no recurrente por cuenta con JWT (`token_sesion_unica`) y la recuperación de contraseña en 2 pasos vía SMTP apoyándose en `RepositorioMongoDB`.
* `CercoVirtualEnMemoria`: Mantiene durante la interacción activa los 4 a 6 vértices normalizados `[0.0, 1.0]`, calcula el porcentaje de área con Shoelace, valida pertenencia con Ray-Casting y obtiene el bounding box sin persistir cercos en base de datos.
* `DetectorYOLOCPU` y `EstrategiaCercoVirtual`: Aíslan la región del cerco aplicando un padding asimétrico (`RNF-02`), escalan `imgsz` dinámicamente a múltiplos de 32 (`160..640`), ejecutan YOLOv11 sobre CPU/RAM (`classes=[0]`), reproyectan al espacio global y filtran con `Point-in-Polygon`.
* `CapturadorRTSP`: Conecta flujos RTSP/HTTP en CPU mediante FFmpeg sobre TCP con enmascaramiento seguro de credenciales.
* `RastreadorByteTrack`, `AnalizadorTrayectoriaRecurrente`, `EvaluadorMerodeo` y `MotorVisionYMerodeo`: Integran seguimiento ByteTrack en coordenadas globales, telemetría de las 8 métricas computacionales con `MonitorTelemetriaProceso`, evaluación de tiempo de permanencia y trayectoria recurrente (deadband, índice de rectitud $S = D/L$ y revisitas en grilla discreta), actualización de umbrales en caliente y máquina de estados del cerco (Verde $\rightarrow$ Amarillo $\rightarrow$ Rojo).
* `EvaluadorExperimentalMP4`: Procesa archivos `.mp4` ejecutando la comparativa dual (`EstrategiaCercoVirtual` vs. `EstrategiaEscenaCompleta`) sobre CPU y RAM, calcula las 8 métricas computacionales y las 4 métricas de efectividad con *Ground Truth* y guarda automáticamente el resultado en `evaluaciones` vinculado a `usuario_id`.

---

## 4. Diseño de Datos y Diccionario de Colecciones en MongoDB Local (Capítulo 6 - Tablas 6 a 9)

El sistema utiliza **3 colecciones** de documentos JSON en MongoDB local dentro de Docker Compose en el servidor del campus universitario (no almacena cercos preconfigurados ni archivos de video `.mp4`):

### 4.1. Colección `usuarios` (Tabla 7)
Almacena las credenciales únicas de los usuarios registrados sin jerarquías, el control de sesión única por cuenta y el código temporal de recuperación.

| Campo | Tipo de Dato | Descripción |
| :--- | :--- | :--- |
| `_id` | `ObjectId` | Identificador único de la cuenta registrada en el sistema. |
| `usuario` | `String` | Nombre de usuario único requerido en el registro directo e inicio de sesión no recurrente. |
| `correo` | `String` | Correo electrónico único vinculado a la cuenta para su registro y envío del código de recuperación. |
| `password_hash` | `String` | Contraseña de la cuenta encriptada de forma segura mediante Bcrypt. |
| `token_sesion_unica` | `String` | Identificador del token activo para garantizar que solo exista una sesión abierta a la vez por usuario. |
| `codigo_recuperacion` | `String` | Código temporal de 6 dígitos generado cuando se solicita restablecer la contraseña (con expiración UTC). |

### 4.2. Colección `alertas` (Tabla 8)
Registra automáticamente cada evento de merodeo confirmado (estado Rojo) vinculado al usuario autenticado junto con su captura fotográfica en formato `.jpg`.

| Campo | Tipo de Dato | Descripción |
| :--- | :--- | :--- |
| `_id` | `ObjectId` | Identificador único del evento de alerta registrado. |
| `usuario_id` | `ObjectId` | Identificador del usuario autenticado propietario de la alerta de merodeo generada. |
| `track_id` | `Number` | Identificador asignado por ByteTrack a la persona que activó la alerta. |
| `motivo_alerta` | `String` | Causa de la alerta: exceso de tiempo de permanencia o trayectoria recurrente. |
| `tiempo_estancia_seg` | `Number` | Tiempo total en segundos que la persona permaneció dentro del cerco. |
| `captura_jpg` | `String` | Fotografía de evidencia del incidente codificada en formato comprimido (`.jpg` Base64 / URI) para visualización web. |
| `ground_truth_alerta` | `Object` | Datos del *Ground Truth* del dataset público asociados a la alerta durante las pruebas de evaluación (clasificación `TP`/`FP` y referencia de anotación) para su extracción en formato `.json`. |
| `fecha_evento` | `DateTime` | Fecha y hora exacta en que se confirmó la alerta de merodeo. |

### 4.3. Colección `evaluaciones` (Tabla 10)
Conserva las 8 métricas computacionales comparativas, los datos del *Ground Truth* del dataset público y las 4 métricas de efectividad operativa (`Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`) vinculadas al usuario que ejecutó el análisis de videos `.mp4` en los modos con cerco virtual y escena completa, para su extracción en formato `.json`.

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
| **Pantalla 1: Inicio de Sesión Única (Figuras 8 y 9)** | `Iniciar Sesión`, `¿Olvidó su Contraseña?`, `Registrarse` | Valida la sesión única por usuario hacia Monitoreo en Vivo (Figura 14), abre Recuperación (Figura 10) o abre Registro de Usuario (Figura 12). |
| **Pantalla 2: Recuperación de Contraseña (Figuras 10 y 11)** | `Enviar Código de Verificación`, `Actualizar Contraseña`, `Reenviar código`, `Volver al Inicio de Sesión` | Envía el código al correo, actualiza la clave en la base de datos y regresa a Inicio de Sesión (Figura 8). |
| **Pantalla 3: Registro de Usuario (Figuras 12 y 13)** | `Registrar Usuario`, `Mostrar`, `Volver al Inicio de Sesión` | Valida unicidad de usuario y correo, verifica coincidencia de claves, guarda la cuenta con Bcrypt sin roles en MongoDB y regresa a Inicio de Sesión (`/login?registrado=1`). |
| **Pantalla 4: Monitoreo en Vivo (Figuras 14, 15 y 16)** | `Iniciar/Detener Cámara`, `Dibujar/Cerrar/Editar/Limpiar Cerco`, `Aplicar Umbrales`, `Ver Captura` | Conecta la cámara (local o RTSP), define de 4 a 6 vértices, muestra las 8 métricas computacionales en vivo, guarda alertas por usuario y abre el visor (Figura 17) o navega por pestañas. |
| **Pantalla 5: Visor Ampliado de Captura (Figura 17)** | `Descargar Imagen .JPG`, `Cerrar`, `X` | Muestra la captura `.jpg` ampliada con sus datos desde MongoDB local, permite descargarla y regresa a Pantalla 4 o Pantalla 7. |
| **Pantalla 6: Modo Evaluación Experimental (Figuras 18, 19 y 20)** | `Seleccionar/Cambiar Video .MP4`, `Limpiar Cerco`, `Ejecutar Comparativa Dual`, `Descargar .JSON` | Carga el video `.mp4`, exige trazar de 4 a 6 vértices, compara las 8 métricas computacionales y 4 de efectividad con *Ground Truth*, guarda automáticamente vinculado al usuario en BD y descarga reporte `.json`. |
| **Pantalla 7: Historial de Alertas y Reportes (Figuras 21 y 22)** | `Aplicar Filtro`, `Ver Captura`, `Ampliar Captura`, `Exportar .CSV / .JSON` | Filtra el historial propio del usuario en MongoDB local, previsualiza la foto `.jpg` en el panel lateral, abre la Pantalla 5 y descarga reportes. |

### 5.2. Rutas REST y Canales WebSocket Oficiales (Tabla 11)

| Ruta o Canal | Método / Protocolo | Propósito en el Sistema |
| :--- | :---: | :--- |
| `/api/auth/login` | `POST / HTTP` | Validar credenciales del usuario y generar el token JWT de sesión única no recurrente por cuenta. |
| `/api/auth/logout` | `POST / HTTP` | Cerrar la sesión única activa de la cuenta liberando su acceso al sistema. |
| `/api/auth/recuperar` | `POST / HTTP` | Generar el código temporal de recuperación vía SMTP y actualizar la contraseña en la base de datos. |
| `/api/auth/registro` | `POST / HTTP` | Validar unicidad de usuario y correo, encriptar la contraseña con Bcrypt y registrar la nueva cuenta sin roles en MongoDB. |
| `/api/auth/verificar` | `GET / HTTP` | Verificar la vigencia del token JWT y de la sesión única activa para guardias de navegación. |
| `/ws/monitoreo` | `WebSocket` | Recibir el cerco de 4 a 6 vértices, fotogramas/RTSP y umbrales (`actualizar_umbrales`) de la sesión, y transmitir detecciones, las 8 métricas computacionales, `estado_cerco` y alertas en vivo. |
| `/api/evaluacion/mp4` | `POST / HTTP` | Subir el video `.mp4`, ejecutar la comparativa dual en CPU y RAM y guardar las 8 métricas computacionales, *Ground Truth* y 4 de efectividad asociadas al usuario en `evaluaciones`. |
| `/api/alertas` | `GET / HTTP` | Consultar el listado histórico de alertas pertenecientes al usuario autenticado y sus capturas fotográficas `.jpg`. |
| `/api/reportes/exportar` | `GET / HTTP` | Descargar los registros de alertas y métricas de evaluación del usuario autenticado en formato `.csv` o `.json`. |

---

## 6. Herramientas DevOps y Elección de Modelos (Capítulos 11 y 12)

### 6.1. Herramientas DevOps (Capítulo 11)
* **Contenerización y Reproducibilidad:** `Docker` y `Docker Compose` (`Dockerfile` + `docker-compose.yml`) para garantizar paridad exacta entre Windows y Linux en el servidor del campus universitario.
* **Gestión de Dependencias:** `uv` o `pip` con `requirements.txt` pineado / `venv`.
* **Control de Versiones:** `Git + GitHub` con trabajo por ramas (`dev`, `feature/US-XX-*`), protección de `main` mediante Pull Requests y `.gitignore` estricto.
* **Gestión de Secretos:** `.env` + `pydantic-settings` (URI de MongoDB local en Docker Compose, credenciales SMTP, enlaces de cámaras RTSP y claves JWT).

### 6.2. Elección de Modelos de Visión Artificial (Capítulo 12)
* **Detector Elegido — YOLOv11 (`n` / `s` / `m` según capacidad de CPU del servidor):** Seleccionado frente a YOLOv12 (mayor consumo de memoria y menor FPS en CPU por capas centradas en atención) y YOLOX-S (8.97M a 25.3M parámetros y brecha entre objetos grandes 54.1 % AP y pequeños 23.3 % AP), debido a su eficiencia computacional con `batch_size = 1`, atención espacial paralela para peatones lejanos o parcialmente ocluidos, baja tasa de falsos positivos con pesos preentrenados COCO sin *fine-tuning* por cámara, estabilidad de confianza para no inducir *ID switches* en el rastreador e integración directa en `ultralytics`.
* **Rastreador Elegido — ByteTrack:** Seleccionado frente a OC-SORT gracias a su asociación cinemática en dos pasadas (empareja primero cajas de alta confianza y rescata detecciones de baja confianza ante oclusiones parciales) mediante IoU y filtro de Kalman sin redes pesadas de apariencia ReID, manteniendo continuidad de identidad (`IDF1`, `MOTA`, bajos `ID Switches` evaluables sobre MOT17, MOT20 e IITB-Corridor) y estando integrado de forma nativa en la tubería oficial de `ultralytics`.
