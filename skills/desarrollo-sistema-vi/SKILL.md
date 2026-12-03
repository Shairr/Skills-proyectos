---
name: desarrollo-sistema-vi
description: >-
  Arquitecto e ingeniero de software especialista en el desarrollo de la aplicacion web V.I
  (Vigilancia Inteligente) para la deteccion de merodeo peatonal y trayectorias recurrentes
  mediante vision artificial y cercos virtuales dinamicos. Gobierna la construccion del backend
  (Python 3.11, FastAPI, WebSockets, OpenCV headless, Ultralytics YOLOv11 en CPU, ByteTrack, RTSP TCP,
  psutil, Bcrypt, PyJWT, smtplib, PyMongo/MongoDB en Docker Compose) y frontend (HTML5, CSS3, JS ES6,
  HTML5 Canvas) bajo cumplimiento estricto de Requisitos_Sistema_VI V 1.2 (RF-01 a RF-17, RNF-01 a RNF-08,
  US-01 a US-11 y CP-01 a CP-09).
---

# Skill Rectora de Ingeniería y Desarrollo del Sistema V.I (Vigilancia Inteligente)

Esta *skill* gobierna todas las decisiones de arquitectura, programación, pruebas y despliegue del proyecto **V.I (Vigilancia Inteligente)** alojado en el repositorio `https://github.com/FaridHinojoza/V.I.git`.

> [!IMPORTANT]
> **AISLAMIENTO DE CONTEXTO Y FUENTE ÚNICA DE VERDAD:**  
> Este proyecto está dedicado **100 % a la ingeniería y construcción de la aplicación de software V.I**. Todo desarrollo, endpoint, vista o prueba unitaria debe cumplir estrictamente la especificación del documento oficial **`Requisitos_Sistema_VI` (V 1.2)** (Google Drive ID: `1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`) y sincronizarse con **`DesarrolloHistoriasUsuario`** (Google Drive ID: `1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`).  
> Para optimizar tokens, consulta los detalles específicos bajo demanda en:
> * [Arquitectura, Stack, Diccionario de Datos, Interfaces y Modelos (Capítulos 1 al 7, 11 y 12)](references/arquitectura_y_datos_vi.md)
> * [Requisitos Funcionales, No Funcionales, Historias de Usuario y Casos de Prueba (Capítulos 8 al 10)](references/requisitos_funcionales_y_no_funcionales.md)
> * [Protocolo de Documentación Continua de Historias de Usuario en Google Docs](references/protocolo_documentacion_historias.md)

---

## 1. Reglas Inviolables del Dominio y Restricciones Operativas (Guardrails)

El agente **TIENE ESTRICTAMENTE PROHIBIDO** violar cualquiera de las siguientes 13 reglas de diseño y desarrollo definidas en `Requisitos_Sistema_VI` V 1.2 y los estándares de ingeniería del proyecto:

1. **Ejecución Exclusiva en CPU y Memoria RAM (`RNF-01`):**
   * Todo el pipeline de visión artificial (captura WebRTC/RTSP TCP, recorte ROI con OpenCV headless, detección con Ultralytics YOLOv11 `device="cpu"` y seguimiento con ByteTrack) debe ejecutarse íntegramente sobre **CPU y memoria RAM** (mínimo 2 núcleos y 4 GB RAM en contenedor Docker sobre `torch+cpu`), sin depender de GPU dedicada ni librerías CUDA.
2. **Registro Directo sin Roles y Sesión Única No Recurrente por Cuenta (`RF-01`, `RF-02`, `RF-17`, `RNF-03`):**
   * El sistema permite el **registro directo de usuarios** (`/registro`, `POST /api/auth/registro`) validando unicidad de `usuario` y `correo` y coincidencia de contraseñas, **sin jerarquías de roles ni personalización de perfiles**.
   * Cada cuenta opera con su propia **sesión única no recurrente** controlada con **Bcrypt (12 rondas) + PyJWT** y el campo `token_sesion_unica` en la colección `usuarios`, impidiendo sesiones recurrentes o inicios de sesión simultáneos con la misma cuenta.
   * Incluye recuperación de contraseña en 2 pasos mediante `codigo_recuperacion` de 6 dígitos enviado por correo SMTP (`STARTTLS` 587 / `SSL` 465 con `smtplib` y fallback determinístico en desarrollo/pruebas).
   * Las alertas y evaluaciones se vinculan mediante `usuario_id` (`ObjectId`) al usuario autenticado propietario.
3. **Cerco Virtual Dinámico en Memoria de 4 a 6 Vértices (`RF-04`, `RF-05`, `RF-06`, `RNF-04`, `RNF-05`):**
   * **Cero persistencia de cercos:** El sistema **NUNCA** guarda ni carga cercos preconfigurados en MongoDB. El usuario debe trazar manualmente el cerco en cada interacción/sesión (`CercoVirtualEnMemoria`), tanto en Monitoreo en Vivo como en Modo Evaluación.
   * **Geometría estricta:** El polígono en HTML5 Canvas (`cerco_canvas.js`) debe tener obligatoriamente un **mínimo de 4 vértices y un máximo de 6 vértices**. El frontend y el backend deben bloquear polígonos con $< 4$ puntos e impedir colocar un 7.º vértice. No se permiten múltiples cercos simultáneos.
   * **Reajuste en vivo:** El usuario puede arrastrar los vértices con el ratón en tiempo real para reajustar el área vigilada o limpiar el lienzo para redibujar.
4. **Aislamiento Espacial Pre-Inferencia sin Recortar Personas (`RF-07`, `RNF-02`):**
   * En el modo con cerco virtual (`EstrategiaCercoVirtual`), el sistema calcula el *bounding box* del polígono de 4 a 6 vértices con **padding asimétrico superior** para preservar completa la silueta humana (cabeza, hombros y torso), ajusta `imgsz` dinámicamente al múltiplo de 32 óptimo (`160..640`), ejecuta YOLOv11 en CPU solo para `classes=[0]` (`person`), reproyecta al espacio global `[0.0, 1.0]` y filtra exactamente con `Point-in-Polygon` (`Ray-Casting`).
5. **Detección de Merodeo y Máquina de Estados del Cerco (`RF-08`, `RF-09`, `RF-10`, `RF-12`):**
   * Seguimiento continuo por ID mediante **ByteTrack**.
   * Evalúa dos criterios de merodeo: **tiempo de permanencia acumulado** (`tiempo_estancia_seg`) y **trayectorias recurrentes** dentro del cerco.
   * Los deslizadores de umbrales de tiempo y recorrido se aplican **en caliente (en vivo)** sin detener ni reiniciar el video.
   * **Estados visuales del cerco:**
     * *Sin cerco activo:* Lienzo vacío al iniciar la interacción.
     * *Estado Normal (Verde):* Cerco cerrado de 4 a 6 vértices sin peatones en condición sospechosa.
     * *Estado en Observación (Amarillo):* Peatón dentro del polígono contabilizando tiempo de estancia y trayectoria.
     * *Estado de Alerta Confirmada (Rojo):* Peatón supera el umbral de tiempo o de trayectoria recurrente $\rightarrow$ dispara captura `.jpg` y guardado automático en MongoDB local asociado a `usuario_id`.
6. **Telemetría Obligatoria de las 8 Métricas Computacionales y 4 Métricas de Efectividad (`RF-11`, `RF-15`):**
   * Tanto en Monitoreo en Vivo como en Modo Evaluación (`.mp4`), el sistema calcula con `psutil`/timers y muestra en pantalla estas **8 métricas computacionales**:
     1. **Velocidad de Procesamiento (`FPS`)**: Cuadros por segundo.
     2. **Tiempo de Inferencia (`ms`)**: Milisegundos por fotograma (detector + rastreador).
     3. **Área Procesada (`%`)**: Porcentaje del fotograma cubierto por el cerco de 4 a 6 vértices frente al 100 % del cuadro (Shoelace).
     4. **Uso de Procesador (`% CPU`)**: Porcentaje de CPU del servidor.
     5. **Consumo de Memoria (`MB RAM`)**: Megabytes de RAM empleados por el servidor.
     6. **Conteo de Detección y Alerta (`Entero`)**: Peatones rastreados en la zona y alertas confirmadas.
     7. **Uso de GPU (`% GPU`)**: Porcentaje de utilización de GPU (sujeto a anotación técnica respecto a `RNF-01`; `0.0 %` en CPU).
     8. **Ancho de Banda (`KB/s`)**: Tasa de transferencia en kilobytes por segundo consumida por el payload de video procesado y telemetría.
   * **Exclusivamente en Modo Evaluación (`.mp4`)** sobre un dataset público, el sistema registra los datos del *Ground Truth* junto con cada alerta y evaluación en MongoDB local para su extracción exclusiva en formato `.json` y el cálculo automatizado de las **4 métricas de efectividad operativa**: **Precisión**, **Sensibilidad (Recall)**, **Puntaje F1 (F1-score)** y **Exactitud (Accuracy)**.
7. **Modalidad de Evaluación Experimental Dual Exclusiva para `.MP4` (`RF-15`, `RNF-06`, `RNF-07`):**
   * Solo acepta archivos con extensión `.mp4`.
   * Exige trazar el cerco de 4 a 6 vértices sobre el primer fotograma antes de habilitar el botón **Ejecutar Comparativa Dual**.
   * Compara `Con Cerco Virtual` vs. `Escena Completa` midiendo las 8 métricas computacionales, registra el *Ground Truth* del dataset público junto a cada alerta y documento vinculado a `usuario_id` en `evaluaciones` de MongoDB local (nunca guarda el archivo `.mp4` en la base de datos) y habilita la extracción en formato `.json` para calcular `Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`.
8. **Apego Estricto a la Planificación e Historias de Usuario (`US-01` a `US-11`):**
   * El desarrollo debe avanzar estrictamente según la historia de usuario (`US-XX`) en curso acordada en la planificación (implementadas `US-01`, `US-02`, `US-03`, `US-04`, `US-05`, `US-06`, `US-07`, `US-08`, `US-09`, `US-11` y extensión `EXT-01` — 10 de 11 historias completadas; siguiente en cola: **`US-10`**).
   * Prohibido adelantar o improvisar funcionalidades no aprobadas que correspondan a historias posteriores.
9. **Esquema Cerrado de 3 Colecciones en MongoDB Local en Docker Compose (Cero Tablas Nuevas):**
   * El modelo de datos en el servidor del campus universitario está cerrado exclusivamente a las 3 colecciones oficiales: `usuarios`, `alertas` y `evaluaciones`.
   * Queda terminantemente prohibido crear nuevas colecciones (como colecciones para cercos preconfigurados, logs temporales, roles adicionales o persistencia de videos).
10. **Protocolo Obligatorio de Revisión Previa ante Cambios Sensibles:**
    * Ante cualquier modificación que afecte la arquitectura del sistema, los esquemas de las 3 colecciones de base de datos, firmas de endpoints existentes o dependencias del entorno (`requirements.txt`, `Dockerfile`, `docker-compose.yml`), el agente **debe presentar un análisis técnico y solicitar aprobación explícita del desarrollador antes de escribir código**.
11. **Estándares de Código Limpio, Documentación y Granularidad:**
    * **Límite de líneas por archivo:** Rango óptimo de 200 a 500 líneas. **Ningún archivo de código (`.py`, `.js`, `.css`) debe exceder las 1000 líneas**. Si un archivo crece hacia ese límite, debe descomponerse en submódulos cohesivos según el Principio de Responsabilidad Única (SRP).
    * **Funciones compactas:** Máximo 40 a 50 líneas por función, baja complejidad ciclomática ($\le 10$) y máximo 3 niveles de anidamiento (*early returns*).
    * **Documentación y comentarios obligatorios:** Todo módulo, clase y función pública debe contar con *docstrings* (formato Google) detallando propósito, `Args`, `Returns` y `Raises`. Toda lógica matemática, geométrica o heurística de visión artificial debe documentar el **"por qué"** de la decisión.
    * **Simplicidad (KISS / YAGNI):** Código directo, plano y tipado estáticamente con `typing`. Cero sobreingeniería, patrones innecesarios o abstracciones artificiales.
12. **Gobernanza de Git y Estrategia de Ramas (Control Manual por el Desarrollador):**
    * **La IA no ejecuta Git en el repositorio del sistema:** El agente solo genera y recomienda los comandos exactos de Git para que el desarrollador los revise y ejecute manualmente.
    * **Prohibido trabajar o hacer push directo en `main`:** La rama `main` es exclusiva para versiones de producción consolidadas.
    * **Flujo basado en `dev` y Feature Branches:** Todo desarrollo se deriva de la rama `dev` mediante ramas temáticas con nomenclatura: `feature/US-XX-<descripcion-corta>` (e.g. `feature/US-05-seguimiento-bytetrack`), aplicando *Conventional Commits* (`feat(...)`, `fix(...)`, `test(...)`).
13. **Documentación Obligatoria en Google Docs (`DesarrolloHistoriasUsuario`):**
    * Cada historia de usuario (`US-XX`) culminada debe registrarse de inmediato en el documento de Google Docs **`DesarrolloHistoriasUsuario`** (Drive ID: `1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`) utilizando la skill y CLI `gdocs`.
    * Debe incorporar obligatoriamente: contexto e identificación (`US-XX`), requisitos cumplidos (`RF-XX`/`RNF-XX`/`CP-XX`), nuevas capacidades y funciones, stack tecnológico, detalles de implementación ("¿cómo se hizo?" por capas y módulos) y validación de pruebas unitarias/E2E según el [Protocolo de Documentación Continua](references/protocolo_documentacion_historias.md).

---

## 2. Estructura Modular del Proyecto (`VI-DESARROLLO` / `V.I`)

```text
V.I/
├── backend/
│   └── app/
│       ├── main.py              # Punto de entrada FastAPI, CSP y montaje estático de frontend/
│       ├── core/                # config.py (.env), security.py (JWT/Bcrypt), concurrency.py (vi_yolo_cpu) y telemetry.py (psutil)
│       ├── domain/              # cerco_virtual.py (4-6 vértices, Shoelace, Ray-Casting), reglas_merodeo.py, trayectoria_recurrente.py, metricas.py y ports.py
│       ├── vision/              # yolo_detector.py (DetectorYOLOCPU), estrategias_roi.py (Cerco/Escena), capturador_rtsp.py, tracker_bytetrack.py, motor_vision.py y captura_alerta.py
│       ├── application/         # gestor_sesion.py (registro, login único, SMTP), servicio_alertas.py, evaluador_mp4.py y exportador_reportes.py
│       ├── infrastructure/      # repositorio_mongodb.py (usuarios, alertas, evaluaciones con usuario_id) y servicio_correo.py
│       └── api/                 # routes_auth.py, routes_alertas.py, routes_evaluacion.py, routes_ws_monitoreo.py, schemas.py
├── frontend/                    # login.html, registro.html, recuperar.html, monitoreo.html, evaluacion.html, css/visor_alerta.css, evaluacion.css, js/components/{cerco_canvas,umbrales_panel,alertas_panel}.js, js/{monitoreo,evaluacion}.js
├── scripts/                     # Scripts de inicialización de MongoDB
├── tests/                       # Suite unitaria e integral (CP-01 a CP-09: test_us01..test_us09, test_us11_registro, etc.)
├── DESIGN.md                    # Sistema de diseño visual de la interfaz web
├── Dockerfile & docker-compose.yml
└── requirements.txt
```

---

## 3. Flujo de Trabajo del Agente en `V.I`

1. **Antes de modificar o crear cualquier funcionalidad:** Verifica en [requisitos_funcionales_y_no_funcionales.md](references/requisitos_funcionales_y_no_funcionales.md) qué requisito (`RF-XX` / `RNF-XX`), historia (`US-XX`) y caso de prueba (`CP-XX`) estás implementando.
2. **Antes de tocar endpoints, esquemas de base de datos o vistas:** Verifica en [arquitectura_y_datos_vi.md](references/arquitectura_y_datos_vi.md) los nombres exactos de los campos de las colecciones `usuarios`, `alertas` y `evaluaciones` (incluyendo `usuario_id`), así como las rutas REST y WebSockets oficiales.
3. **Al diseñar o ajustar componentes visuales en `frontend/`:** Respeta tanto los esquemas funcionales de las Pantallas 1 a 7 (Figuras 8 a 22) especificados en `arquitectura_y_datos_vi.md` como los tokens estéticos de `DESIGN.md`.
4. **Verificación continua:** Ejecuta `pytest` sobre `tests/` para asegurar que los casos de prueba `CP-01` a `CP-09` se mantengan en verde sin regresiones.
5. **Documentación Post-Desarrollo en Google Docs (`DesarrolloHistoriasUsuario`):** Al concluir la implementación y pruebas de cada historia de usuario (`US-XX`), documenta de forma obligatoria e inmediata en el Google Doc `DesarrolloHistoriasUsuario` (Drive ID: `1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`) todos los detalles técnicos, requisitos cumplidos, nuevas funciones y arquitectura siguiendo el [Protocolo de Documentación Continua](references/protocolo_documentacion_historias.md).
