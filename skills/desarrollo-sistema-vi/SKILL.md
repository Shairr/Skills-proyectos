---
name: desarrollo-sistema-vi
description: >-
  Arquitecto e ingeniero de software especialista en el desarrollo de la aplicacion web V.I
  (Vigilancia Inteligente) para la deteccion de merodeo peatonal y trayectorias recurrentes
  mediante vision artificial y cercos virtuales dinamicos. Gobierna la construccion del backend
  (Python 3.11, FastAPI, WebSockets, OpenCV, Ultralytics YOLO, ByteTrack, psutil, Bcrypt, PyJWT,
  PyMongo/MongoDB Atlas) y frontend (HTML5, CSS, JS ES6, HTML5 Canvas) bajo cumplimiento estricto
  del documento oficial Requisitos_Sistema_VI (RF-01 a RF-16, RNF-01 a RNF-08, US-01 a US-10 y CP-01 a CP-08).
---

# Skill Rectora de Ingeniería y Desarrollo del Sistema V.I (Vigilancia Inteligente)

Esta *skill* gobierna todas las decisiones de arquitectura, programación, pruebas y despliegue del proyecto **V.I (Vigilancia Inteligente)** alojado en el repositorio `https://github.com/FaridHinojoza/V.I.git`.

> [!IMPORTANT]
> **AISLAMIENTO DE CONTEXTO Y FUENTE ÚNICA DE VERDAD:**  
> Este proyecto está dedicado **100 % a la ingeniería y construcción de la aplicación de software V.I**. Todo desarrollo, endpoint, vista o prueba unitaria debe cumplir estrictamente la especificación del documento oficial **`Requisitos_Sistema_VI`** (Google Drive ID: `1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`).  
> Para optimizar tokens, consulta los detalles específicos bajo demanda en:
> * [Arquitectura, Stack, Diccionario de Datos e Interfaces (Capítulos 1 al 7)](references/arquitectura_y_datos_vi.md)
> * [Requisitos Funcionales, No Funcionales, Historias de Usuario y Casos de Prueba (Capítulos 8 al 10)](references/requisitos_funcionales_y_no_funcionales.md)

---

## 1. Reglas Inviolables del Dominio y Restricciones Operativas (Guardrails)

El agente **TIENE ESTRICTAMENTE PROHIBIDO** violar cualquiera de las siguientes 7 reglas de diseño definidas en `Requisitos_Sistema_VI`:

1. **Ejecución Exclusiva en CPU y Memoria RAM (`RNF-01`):**
   * Todo el pipeline de visión artificial (recorte ROI con OpenCV, detección con Ultralytics YOLO y seguimiento con ByteTrack) debe ejecutarse íntegramente sobre **CPU y memoria RAM** (mínimo 2 núcleos y 4 GB RAM en contenedor Docker), sin depender de GPU dedicada ni CUDA.
2. **Usuario Único con Sesión Única No Recurrente (`RF-01`, `RF-02`, `RNF-03`):**
   * El sistema opera con una **cuenta única** en la colección `usuarios` de MongoDB Atlas.
   * No existen roles jerárquicos, ni registro público de múltiples usuarios, ni personalización de perfiles.
   * La sesión se controla con **Bcrypt + PyJWT** y el campo `token_sesion_unica` en base de datos, impidiendo sesiones recurrentes o inicios de sesión simultáneos. Incluye recuperación de contraseña en 2 pasos mediante `codigo_recuperacion` enviado al correo registrado.
3. **Cerco Virtual Dinámico en Memoria de 4 a 6 Vértices (`RF-04`, `RF-05`, `RF-06`, `RNF-04`, `RNF-05`):**
   * **Cero persistencia de cercos:** El sistema **NUNCA** guarda ni carga cercos preconfigurados en MongoDB Atlas. El usuario debe trazar manualmente el cerco en cada interacción/sesión (`CercoVirtualEnMemoria`), tanto en Monitoreo en Vivo como en Modo Evaluación.
   * **Geometría estricta:** El polígono en HTML5 Canvas debe tener obligatoriamente un **mínimo de 4 vértices y un máximo de 6 vértices**. El frontend y el backend deben bloquear polígonos con $< 4$ puntos e impedir colocar un 7.º vértice. No se permiten múltiples cercos simultáneos.
   * **Reajuste en vivo:** El usuario puede arrastrar los vértices con el ratón en tiempo real para reajustar el área vigilada o limpiar el lienzo para redibujar.
4. **Aislamiento Espacial Pre-Inferencia sin Recortar Personas (`RF-07`, `RNF-02`):**
   * En el modo con cerco virtual (`EstrategiaCercoVirtual`), el sistema aísla la región del polígono de 4 a 6 vértices concentrando la detección de YOLO exclusivamente en las personas (`class 0`) dentro del área activa y asegurando que el recorte conserve completa la figura de los peatones (`Point-in-Polygon` + bounding box del polígono).
5. **Detección de Merodeo y Máquina de Estados del Cerco (`RF-08`, `RF-09`, `RF-10`, `RF-12`):**
   * Seguimiento continuo por ID mediante **ByteTrack**.
   * Evalúa dos criterios de merodeo: **tiempo de permanencia acumulado** (`tiempo_estancia_seg`) y **trayectorias recurrentes** dentro del cerco.
   * Los deslizadores de umbrales de tiempo y recorrido se aplican **en caliente (en vivo)** sin detener ni reiniciar el video.
   * **Estados visuales del cerco:**
     * *Sin cerco activo:* Lienzo vacío al iniciar la interacción.
     * *Estado Normal (Verde):* Cerco cerrado de 4 a 6 vértices sin peatones en condición sospechosa.
     * *Estado en Observación (Amarillo):* Peatón dentro del polígono contabilizando tiempo de estancia y trayectoria.
     * *Estado de Alerta Confirmada (Rojo):* Peatón supera el umbral de tiempo o de trayectoria recurrente $\rightarrow$ dispara captura `.jpg` y guardado automático en MongoDB Atlas.
6. **Telemetría Obligatoria de las 6 Métricas Operativas (`RF-11`):**
   * Tanto en Monitoreo en Vivo como en Modo Evaluación (`.mp4`), el sistema calcula con `psutil`/timers y muestra en pantalla exactamente estas **6 métricas**:
     1. **Velocidad de Procesamiento (`FPS`)**: Cuadros por segundo.
     2. **Tiempo de Inferencia (`ms`)**: Milisegundos por fotograma (detector + rastreador).
     3. **Área Procesada (`%`)**: Porcentaje del fotograma cubierto por el cerco de 4 a 6 vértices frente al 100 % del cuadro.
     4. **Uso de Procesador (`% CPU`)**: Porcentaje de CPU del servidor.
     5. **Consumo de Memoria (`MB RAM`)**: Megabytes de RAM empleados por el servidor.
     6. **Conteo de Detección y Alerta (`Entero`)**: Peatones rastreados en la zona y alertas confirmadas.
7. **Modalidad de Evaluación Experimental Dual Exclusiva para `.MP4` (`RF-15`, `RNF-06`, `RNF-07`):**
   * Solo acepta archivos con extensión `.mp4`.
   * Exige trazar el cerco de 4 a 6 vértices sobre el primer fotograma antes de habilitar el botón **Ejecutar Comparativa Dual**.
   * Compara `Con Cerco Virtual` vs. `Escena Completa` midiendo las 6 métricas, guarda automáticamente el documento comparativo en la colección `evaluaciones` de MongoDB Atlas (nunca guarda el archivo `.mp4` en la base de datos) y habilita exportación en `.csv` y `.json`.

---

## 2. Estructura Modular del Proyecto (`VI-SISTEMA`)

```text
VI-SISTEMA/
├── backend/
│   └── app/
│       ├── main.py              # Punto de entrada FastAPI y montaje estático de frontend/
│       ├── core/                # Configuración (.env), seguridad JWT/Bcrypt, concurrencia y telemetría psutil
│       ├── domain/              # CercoVirtualEnMemoria (4-6 vértices), reglas de merodeo, alertas, métricas y puertos
│       ├── vision/              # EstrategiaCercoVirtual, EstrategiaEscenaCompleta, YOLO Singleton, ByteTrack, MotorVisionYMerodeo
│       ├── application/         # GestorSesionUnica, EvaluadorExperimentalMP4, exportador .csv/.json
│       ├── infrastructure/      # RepositorioMongoDBAtlas (usuarios, alertas, evaluaciones) y servicio SMTP
│       └── api/                 # Endpoints REST (/api/auth/*, /api/evaluacion/mp4, /api/alertas, /api/reportes/exportar) y WS (/ws/monitoreo)
├── frontend/                    # Vistas HTML5/CSS/JS ES6, controlador HTML5 Canvas (4-6 vértices) y cliente WebSocket
├── scripts/                     # Scripts de inicialización de usuario único en MongoDB Atlas
├── tests/                       # Pruebas unitarias y de aceptación (CP-01 a CP-08)
├── DESIGN.md                    # Sistema de diseño visual de la interfaz web
├── Dockerfile & docker-compose.yml
└── requirements.txt
```

---

## 3. Flujo de Trabajo del Agente en `VI-SISTEMA`

1. **Antes de modificar o crear cualquier funcionalidad:** Verifica en [requisitos_funcionales_y_no_funcionales.md](references/requisitos_funcionales_y_no_funcionales.md) qué requisito (`RF-XX` / `RNF-XX`), historia (`US-XX`) y caso de prueba (`CP-XX`) estás implementando.
2. **Antes de tocar endpoints, esquemas de base de datos o vistas:** Verifica en [arquitectura_y_datos_vi.md](references/arquitectura_y_datos_vi.md) los nombres exactos de los campos de las colecciones `usuarios`, `alertas` y `evaluaciones`, así como las rutas REST y WebSockets oficiales.
3. **Al diseñar o ajustar componentes visuales en `frontend/`:** Respeta tanto los esquemas funcionales de las Figuras 8 a 15 especificados en `arquitectura_y_datos_vi.md` como los tokens estéticos de `DESIGN.md`.
4. **Verificación continua:** Ejecuta `pytest` sobre `tests/` para asegurar que los casos de prueba `CP-01` a `CP-08` se mantengan en verde.
