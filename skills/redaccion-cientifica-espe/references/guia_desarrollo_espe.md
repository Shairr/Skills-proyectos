# Guía Metodológica para la Sección de Desarrollo, Materiales, Métodos e Ilustraciones (ESPE)

Este documento destila las directrices académicas de las tres guías oficiales de la Unidad 2 de **Lectura y Redacción de Textos Académicos** (ESPE) y las alinea con el manuscrito activo en LaTeX [EscritoU1_Grupo2_Celi_Hinojoza.tex](../../../../ARTICULO/EscritoU1_Grupo2_Celi_Hinojoza.tex):
1. `GUIAS/Material Segunda Unidad.pdf` (Dra. Graciela Guerrero, ESPE — Sección 3, Materiales/Herramientas, Método/Metodología/Framework, Arquitectura, Diagramas y HCI).
2. `GUIAS/How to Write the Material (Patients)-237-241.pdf` (Nundy et al., 2022, Cap. 19 — Redacción de Materiales y Métodos).
3. `GUIAS/How to Add Illustrations-262-269.pdf` (Nundy et al., 2022, Cap. 23 — Inclusión y formato de ilustraciones científicas).

---

## 1. Propósito, Título y Estructura de la Sección 3 en el Manuscrito LNCS

1. **Denominación recomendada en Springer LNCS (`EscritoU1_Grupo2_Celi_Hinojoza.tex`):**
   * Las opciones avaladas por la cátedra son *Architecture Design and Implementation*, *Method*, *Architecture and Development* o *Materials and Method*. Para el manuscrito en español, usar `\section{Materiales y métodos}` o `\section{Arquitectura y desarrollo}`, pudiendo organizar los contenidos mediante subsecciones (`\subsection{...}`) o flujo continuo conciso.
2. **Propósito científico central (Nundy et al., Cap. 19; Material Unidad 2):**
   * Describir con exactitud y detalle qué se hizo, cuánto, con qué frecuencia, dónde, cuándo y por qué (`what`, `how much`, `how often`, `where`, `when`, `why`), permitiendo que cualquier revisor o investigador externo **evalúe cómo se ejecutó el estudio** y **pueda replicarlo de forma independiente**.
3. **Tiempo verbal y voz narrativa:**
   * Redactar **en tiempo pasado** (ej. *"se implementó"*, *"se configuró"*, *"se evaluó"*, *"se ejecutó"*) con voz impersonal académica consistente con `\section{Trabajos relacionados}` del archivo `.tex`.
4. **Esquema de cinco pasos para Materiales y Métodos (Nundy et al., Fig. 19.1):**
   1. **Paso 1 — Reafirmar el enunciado de investigación:** Recordar brevemente qué pregunta o comparación experimental responde la metodología.
   2. **Paso 2 — Explicar cómo se ejecutó el experimento y la arquitectura:** Describir secuencialmente la arquitectura del sistema, los módulos y el procedimiento algorítmico paso a paso.
   3. **Paso 3 — Definir criterios de inclusión, exclusión y definiciones operativas:** Especificar los conjuntos de datos seleccionados, secuencias MP4, clase peatonal (`class 0`), exclusiones de alcance (como giros bruscos o análisis sin cerco activo) y definiciones geométricas del polígono de 4 a 6 vértices.
   4. **Paso 4 — Describir cómo se recolectaron los datos:** Detallar la captura de video, el registro de *Ground Truth* y la adquisición de telemetría operativa.
   5. **Paso 5 — Describir cómo se analizaron los datos:** Definir las métricas computacionales (8 métricas), las métricas de efectividad (4 métricas) y el protocolo de comparación controlada Con Cerco Virtual Dinámico frente a Escena Completa.

---

## 2. Reglas para Materiales y Herramientas (Material Segunda Unidad, Diapositivas 80–84)

1. **Regla de Párrafo Único Justificado:**
   * Todos los materiales y herramientas relevantes deben presentarse **en un solo párrafo cohesivo**, evitando listas con viñetas sueltas o enumeraciones con dos puntos (`:`).
2. **Exclusión de Herramientas Tradicionales Genéricas:**
   * **No** citar ni mencionar herramientas genéricas de oficina o cómputo estándar (como "se utilizó una computadora" o editores comunes), **a menos que posean características técnicas únicas y necesarias** para el experimento (por ejemplo, especificar que la inferencia se restringió estrictamente a procesamiento en CPU y memoria RAM sin aceleración por GPU CUDA, indicando la capacidad del procesador y memoria de prueba cuando afecte directamente la latencia medida).
3. **Seis Categorías de Recursos a Cubrir con Justificación Técnica:**
   * **Hardware:** Cámaras o flujos de video de entrada y entorno de ejecución CPU/RAM sin GPU dedicada.
   * **Software:** Lenguaje Python y motor de base de datos MongoDB local para persistencia aislada de alertas y evaluaciones.
   * **Frameworks y Bibliotecas:** FastAPI o servidor web asíncrono, Ultralytics YOLOv11, ByteTrack, OpenCV, NumPy y `psutil`, especificando versiones relevantes cuando impacten la reproducibilidad.
   * **Datos:** Secuencias experimentales en formato MP4 procedentes de conjuntos de datos de referencia como MOT17, MOT20 e IITB-Corridor junto con archivos de anotación *Ground Truth*.
   * **Infraestructura:** Contenedores Docker y Docker Compose para garantizar un entorno de ejecución reproducible y aislado.
   * **Herramientas de Evaluación:** Módulo de telemetría en vivo mediante `psutil`, registro estructurado en JSON y CSV, y suite de pruebas automatizadas.
4. **Prohibiciones Estrictas en Materiales y Herramientas:**
   * **Prohibido listar tecnologías sin explicar por qué fueron elegidas** ni qué función específica cumplen en la solución (error ejemplificado en la cátedra: decir que se usaron "porque son herramientas modernas y fáciles de utilizar").
   * **Prohibido mezclar herramientas de desarrollo con metodologías** de investigación.
   * **Prohibido copiar descripciones comerciales de fabricantes**, incluir especificaciones irrelevantes, mencionar inteligencia artificial sin especificar los datos requeridos o atribuirse hardware/licencias que no se poseen.

---

## 3. Distinción Obligatoria entre Método, Metodología y Marco de Trabajo (Diapositivas 85–87)

En la prosa de la Sección 3 nunca deben confundirse estos tres conceptos:
1. **Método:** Procedimiento o técnica específica para ejecutar una tarea puntual (ej. algoritmo de cruce de rayos o *Ray-Casting*, fórmula de Gauss o *Shoelace*, filtro de Kalman en ByteTrack, escalado dinámico `imgsz`, prueba comparativa controlada Con Cerco frente a Escena Completa).
2. **Metodología:** Conjunto organizado de métodos y procedimientos científicos para alcanzar el objetivo de investigación (en este artículo, la **metodología experimental comparativa** y de validación de artefacto tecnológico bajo diseño controlado).
3. **Marco de Trabajo (*Framework*):** Enfoque estructurado que organiza prácticas de desarrollo de software (ej. Scrum, Kanban, CRISP-DM). Un marco ágil como Scrum **no sustituye** la metodología de investigación científica ni debe redactarse como justificación investigativa (prohibido escribir *"Se utilizó Scrum porque facilita el trabajo en equipo"*).

---

## 4. Arquitectura, Flujo de Interacción HCI y Diagramas (Diapositivas 88–132)

1. **Enfoque Arquitectónico Conceptual y Funcional:**
   * Describir la arquitectura como la estructura conceptual, capas, flujo de datos y comportamiento funcional del sistema (arquitectura **Cliente-Servidor**, **modular por capas** de presentación, lógica algorítmica de visión artificial y persistencia en MongoDB, con transiciones **dirigidas por eventos** para los estados Normal, Observación y Alerta Confirmada), evitando transcribir sintaxis cruda de código o nombres internos de clases HTML/CSS.
2. **Flujo de Interacción Humano-Computador (HCI) e ISO 9241:**
   * Cuando se describa el mecanismo interactivo mediante el cual el operador define y reajusta manualmente los vértices del cerco virtual de 4 a 6 puntos, articular los elementos del flujo de interacción (Acción del operador, Respuesta del sistema, Decisión espacial, Retroalimentación cromática Verde/Amarillo/Rojo, Estado activo y Recuperación ante ajuste), alineados con principios de usabilidad, eficacia y eficiencia de **ISO 9241-11 / 9241-210** y visibilidad del estado del sistema de Nielsen, manteniendo el enfoque 100 % científico.
3. **Diagramas Recomendados para la Sección 3:**
   * **Diagrama de Arquitectura / Componentes:** Relación entre adquisición de video (WebRTC/RTSP TCP/MP4), módulo de recorte pre-inferencia con margen asimétrico, detector YOLOv11 en CPU, rastreador ByteTrack, evaluador de merodeo, telemetría y almacenamiento en MongoDB.
   * **Diagrama de Flujo o Secuencia del Pipeline:** Flujo paso a paso desde el fotograma entrante hasta la reproyección afín, cruce de rayos y máquina de estados.
   * **Diagrama de Despliegue o Esquema de Datos:** Contenedorización en Docker Compose y colecciones en MongoDB si aporta claridad estructural.

---

## 5. Diez Reglas para Ilustraciones y Capturas Experimentales (Nundy et al., Cap. 23)

Toda figura añadida en `\section{Materiales y métodos}` (y en Resultados) debe cumplir estrictamente estas diez reglas:
1. **Valor científico y privacidad obligatoria:** Cada figura debe aportar comprensión técnica real; en capturas de videovigilancia que muestren peatones identificables, **ocultar o difuminar los rostros/ojos** para resguardar la privacidad.
2. **Recorte limpio:** Eliminar fechas irrelevantes, barras del navegador o información personal de las capturas, sin recortar en exceso el contexto visual necesario para entender la escena.
3. **Leyendas (`\caption`) descriptivas y autosuficientes:** Explicar claramente qué fenómeno o componente resalta la figura.
4. **Cero abreviaturas en las leyendas:** **Evitar siglas o abreviaturas en los `\caption` de las figuras** (Regla 4 de Nundy et al.: escribir las palabras completas, por ejemplo *"región de interés"*, *"cuadros por segundo"*, *"detección de objetos"* en lugar de siglas aisladas).
5. **Numeración serial y referencia textual obligatoria:** Numerar consecutivamente (`Figura 2`, `Figura 3`...) y describir explícitamente cada figura dentro del cuerpo del texto antes o junto a su aparición.
6. **Indicadores visuales claros:** Usar flechas, vértices numerados, cajas envolventes o polígonos coloreados para señalar exactamente lo que se destaca en la imagen.
7. **Comparativas visuales Antes / Después (Paneles `a` y `b`):** Aprovechar pares comparativos (ej. `Figura Xa` escena completa frente a `Figura Xb` recorte con margen asimétrico del cerco virtual dinámico) para evidenciar visualmente la reducción del área procesada.
8. **Archivos independientes y formato compatible:** Guardar cada imagen como archivo independiente de alta resolución (`.png`, `.jpg` o `.eps` en la carpeta `img/`) compatible con la plantilla `llncs`.
9. **Moderación y consistencia visual:** Respetar el límite razonable de figuras del manuscrito y mantener tipografía y paleta consistentes en todos los diagramas.
10. **Diagramas esquemáticos frente a narrativa densa:** Preferir diagramas de flujo o arquitectura cuando una secuencia de procesamiento sería confusa o extensa solo en prosa (Nundy et al., 19.6 y 23.5).

---

## 6. Errores Comunes Prohibidos en la Sección de Desarrollo (Nundy et al., 19.5)

1. **No redactar como receta o manual de instrucciones:** Prohibido escribir en modo imperativo (*"Primero seleccione el video, luego haga clic..."*); describir en pasado lo que el protocolo ejecutó.
2. **No mezclar Resultados ni Discusión dentro de Métodos:** Los valores experimentales obtenidos en pruebas comparativas finales pertenecen a la sección de Resultados, y la discusión de ventajas o desventajas de las tecnologías pertenece a Discusión (solo se justifica por qué se eligió cada componente antes del experimento).
3. **No repetir antecedentes teóricos:** El estado del arte ya quedó en Introducción y Trabajos Relacionados.
4. **No incluir detalles triviales irrelevantes:** Omitir pasos administrativos menores o nombres de tareas operativas sin impacto científico.
5. **Reglas de estilo inviolables del manuscrito ESPE:** Mantener **cero emojis**, **cero dos puntos (`:`) en prosa narrativa** y **cero aclaraciones entre paréntesis `(...)` en prosa narrativa**, integrando toda precisión mediante comas, conectores lógicos o ecuaciones formateadas.

---

## 7. Estado de Continuidad en `ARTICULO/EscritoU1_Grupo2_Celi_Hinojoza.tex`

Al redactar o insertar la Sección 3 en `ARTICULO/EscritoU1_Grupo2_Celi_Hinojoza.tex`, verificar obligatoriamente la continuidad con las secciones previas ya consolidadas:
* **Clase y formato:** `\documentclass[runningheads]{llncs}` con `\renewcommand{\tablename}{Tabla}`.
* **Secuencia de figuras:** `Figura 1` (`\label{fig1}`, `img/PRISMA.png`) ya pertenece a Trabajos Relacionados; por tanto, la primera figura de Desarrollo debe ser **`Figura 2` (`\label{fig2}`)**.
* **Secuencia de tablas:** `Tabla 1` (`\label{tab1}`) y `Tabla 2` (`\label{tab2}`) ya pertenecen a Trabajos Relacionados; por tanto, la primera tabla de Desarrollo (por ejemplo, síntesis de parámetros o métricas) debe ser **`Tabla 3` (`\label{tab3}`)**.
* **Línea base bibliográfica conectada:** El último párrafo de Trabajos Relacionados deja establecido el uso de detectores YOLO de una etapa, rastreadores livianos como ByteTrack, cercos virtuales dinámicos ajustables manualmente por el usuario, criterios de permanencia y cambios de trayectoria, y el referente de Li y Huang `\cite{li2024}` sobre conjuntos como MOT17, MOT20 e IITB-Corridor `\cite{li2024,zhang2023}`. Toda referencia citada en Desarrollo debe existir en `\begin{thebibliography}` (respetando el corpus cerrado de 21 entradas `\bibitem` existentes en el `.tex`).
