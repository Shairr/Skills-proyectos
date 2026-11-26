# Protocolo de Documentación Continua de Historias de Usuario en Google Docs (`DesarrolloHistoriasUsuario`)

Este protocolo establece el estándar oficial y obligatorio para documentar de manera incremental, estructurada y técnica cada Historia de Usuario (`US-01` a `US-11`) desarrollada en el proyecto **V.I (Vigilancia Inteligente)**.

---

## 1. Documento Oficial y Acceso

* **Título del Documento en Google Docs:** `DesarrolloHistoriasUsuario`
* **Google Drive Document ID:** `1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`
* **Enlace de Acceso Web:** `https://docs.google.com/document/d/1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs/edit`
* **Herramientas de Edición:** Skill y CLI `gdocs` (`gdocs mutate import-md <archivo.md> --update <DOC_ID> --auto-fit-tables` o actualizaciones granulares preservando comentarios).
* **Impacto en la Redacción Científica:** La información técnica registrada en este documento alimenta dinámicamente la sección de Desarrollo y Metodología Experimental del artículo científico de la ESPE a través de la referencia destilada en la skill `redaccion-cientifica-espe` (`desarrollo_sistema_historias.md`).

---

## 2. Momento de Ejecución en el Ciclo de Vida del Software

La documentación en `DesarrolloHistoriasUsuario` **debe ejecutarse de manera obligatoria e inmediata al culminar el desarrollo de cada historia de usuario**, tras haberse completado:
1. La implementación del código fuente (frontend y/o backend).
2. Las pruebas unitarias y de integración asociadas en `tests/unit/`.
3. La verificación de cumplimiento de los criterios de aceptación verificables y casos de prueba (`CP-01` a `CP-09`).

---

## 3. Estructura Obligatoria por Historia de Usuario

Cada historia de usuario integrada en el documento debe contener estrictamente las siguientes 6 secciones técnicas:

### 3.1. Identificación y Contexto
* **Código de Historia:** `US-XX`
* **Épica Asociada:** `EP-XX`
* **Título Descriptivo:** Resumen claro de la funcionalidad.
* **Formulación de la Historia:** "Como [rol], quiero [acción/funcionalidad] para [beneficio/propósito]".
* **Criterio de Aceptación Verificable:** Condición exacta y comprobable de finalización según `Requisitos_Sistema_VI` V 1.1 (Tabla 15).

### 3.2. Requisitos del Sistema Satisfechos
* **Requisitos Funcionales (`RF-01` a `RF-17`):** Códigos y descripciones precisas de los RF cubiertos (Tabla 12).
* **Requisitos No Funcionales (`RNF-01` a `RNF-08`):** Códigos y restricciones de ingeniería cumplidas (Tabla 13: CPU/RAM, preservación de silueta, sesión única por cuenta sin roles, memoria efímera, MongoDB local en Docker Compose, etc.).
* **Caso de Prueba Asociado (`CP-01` a `CP-09`):** Identificador, escenario de prueba y resultado esperado según la matriz de trazabilidad (Tablas 16 y 17).

### 3.3. Nuevas Funcionalidades y Capacidades del Sistema
* Descripción detallada de qué nuevas acciones o comportamientos puede realizar ahora el aplicativo web V.I que antes no estaban disponibles.
* Flujo de usuario e interactividad en pantalla.

### 3.4. Tecnologías, Librerías y Protocolos Utilizados
* Especificación concreta del stack técnico involucrado:
  * Backend: Python 3.11, librerías estándar y de terceros con su propósito (`FastAPI`, `ultralytics`, `opencv-python-headless`, `psutil`, `smtplib`, etc.).
  * Frontend: HTML5 Canvas 2D, Web APIs nativas, JavaScript ES6, CSS3.
  * Protocolos de Red: REST HTTP, WebSockets, RTSP/TCP, esquemas Pydantic y formatos de intercambio (JSON).
  * Seguridad y Criptografía: Algoritmos empleados (Bcrypt, JWT HMAC-SHA256, `secrets.compare_digest`, CSP).
  * Persistencia: Colecciones afectadas en MongoDB local en Docker Compose (`usuarios`, `alertas`, `evaluaciones` con `usuario_id`) o justificación de cero persistencia en memoria.

### 3.5. Detalles Técnicos de Implementación (¿Cómo se hizo?)
* **Arquitectura por Capas:** Desglose del impacto en Dominio, Visión, Aplicación, Infraestructura, API REST/WebSockets y Frontend.
* **Módulos, Clases y Archivos Modificados/Creados:** Rutas exactas en el repositorio y responsabilidad de cada archivo.
* **Lógica Algorítmica y Matemáticas:** Explicación técnica de heurísticas, fórmulas matemáticas (e.g., Gauss/Shoelace, Ray-Casting, Bounding Box con padding asimétrico, escalado `imgsz` múltiplo de 32), máquinas de estado o flujos de autenticación.
* **Estándares de Código Limpio:** Respeto al rango de 200 a 500 líneas por archivo (límite estricto `< 1000` líneas), funciones compactas y tipado estático con `typing`.

### 3.6. Validación, Pruebas y Cobertura
* Detalle de los casos de prueba unitarios, de integración o en contenedor Docker implementados en `tests/`.
* Comprobación del resultado esperado contra el criterio de aceptación y verificación de regresión completa.
