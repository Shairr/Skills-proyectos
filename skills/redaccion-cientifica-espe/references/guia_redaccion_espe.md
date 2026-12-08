# Guía de Redacción de Artículos Científicos - ESPE

Normativa metodológica y estándares de redacción académica para la materia de **Lectura y Redacción de Textos Académicos** (Universidad de las Fuerzas Armadas ESPE).

---

## 1. Principio Rector del Documento
* El manuscrito sigue la estructura canónica internacional **IMRyD** (Introducción, Métodos, Resultados y Discusión).
* Toda afirmación empírica, metodológica o conceptual debe estar respaldada por los **articulos autorizados de 18 artículos** de la investigación.
* No se admiten opiniones sin sustento ni afirmaciones absolutas ("demuestra definitivamente", "soluciona todos los problemas"). Se debe emplear un tono cauto y riguroso (*hedging*: "los resultados sugieren", "es consistente con", "permite mitigar").

---

## 2. Normas Estrictas para la Redacción de la INTRODUCCIÓN

La introducción consta de **5 componentes obligatorios articulados en prosa continua y fluida, conectando las ideas de cada párrafo**:

> [!IMPORTANT]
> **PROHIBICIÓN ABSOLUTA DE SUBTÍTULOS INTERNOS:**  
> La Introducción **NO debe contener subtítulos** como "Antecedentes", "Problema", "Objetivo", "Alcance" o "Estructura". Cada sección debe conectarse orgánicamente mediante conectores lógicos de transición en un solo flujo textual coherente.

> [!WARNING]
> **LÍMITE MÁXIMO DE CITAS EN LA INTRODUCCIÓN:**  
> Se permite citar como **máximo a 10 autores** en toda la introducción. El exceso de citas recarga el texto y desdibuja la voz de los autores del paper.

### Componente 1: Antecedentes (Background)
* **Objetivo:** Contextualizar el campo de investigación con literatura científica previa, demostrando que:
  1. El problema existe en la realidad y no es una suposición abstracta.
  2. Ha sido estudiado previamente por la comunidad científica.
  3. Las investigaciones previas presentan limitaciones que justifican continuar investigando.
* **Contenido obligatorio:**
  * Conceptos fundamentales: Sistemas Inteligentes de Vigilancia (ISS), definición de merodeo (*loitering*) y análisis de trayectorias recurrentes.
  * Evolución tecnológica general: Desde visión por computador clásica (descriptores manuales, HOG, modelos gaussianos mixtos) hasta el aprendizaje profundo (CNNs 2D/3D, RNNs, autoencoders).
  * Limitación estructural compartida: La inferencia sobre el encuadre visual completo (*full-frame*) obliga a procesar ruido de fondo y áreas sin interés, saturando CPU/GPU/memoria.
* **Lo que NO debe ir en Antecedentes (Error crítico identificado por el docente):**
  * NO incluir resultados de evaluación específicos ni métricas aisladas de papers particulares (ej. Lee & Park alcanzando 96.6% o Zhao con LiDAR). Esos estudios primarios pertenecen a la sección de **Trabajos Relacionados**.

### Componente 2: Planteamiento del Problema
* **Objetivo:** Justificar la necesidad imperiosa del estudio a pesar de que ya existan investigaciones previas.
* **Contenido obligatorio:**
  * El **dilema de compensación algorítmica**: La literatura evidencia un compromiso irresoluble entre precisión en tiempo real y costo computacional.
  * Explicar los dos extremos del dilema:
    1. Si se aplican modelos profundos densos (extracción de apariencia, flujo óptico), la tasa de cuadros por segundo (FPS) cae drásticamente.
    2. Si se aplican detectores ligeros o filtros heurísticos estáticos, se generan falsos positivos y fallos ante oclusiones y cambios de iluminación.
  * Señalar con precisión el **vacío de conocimiento**: Ningún modelo actual realiza una restricción espacial dinámica *previa* a la inferencia pesada que libere recursos computacionales en la videovigilancia de merodeo.

### Componente 3: Objetivo de la Investigación
* **Objetivo:** Establece con precisión matemática y empírica qué busca determinar o lograr el estudio.
* **Reglas inviolables del Objetivo:**
  * **NO lleva citas:** Es formulación exclusiva de los autores del manuscrito.
  * Formulado con un **verbo en infinitivo** evaluable mediante resultados empíricos ("Evaluar", "Determinar", "Comparar").
  * **Estructura oficial:**
    $$\text{VERBO EN INFINITIVO} + \text{QUÉ SE VA A HACER} + \text{DÓNDE / EN QUÉ SISTEMA} + \text{PARA QUÉ PROPÓSITO}$$
  * *Fórmula aplicada al proyecto:*
    > *"Evaluar el impacto de los cercos virtuales dinámicos sobre la precisión de clasificación y el costo computacional frente al procesamiento de escena completa en modelos de detección orientados al merodeo peatonal, para determinar su viabilidad algorítmica en tiempo real."*

### Componente 4: Alcance de la Investigación
* **Objetivo:** Definir los límites operacionales y metodológicos de la investigación.
* **Contenido:**
  * **Lo que se sabe:** Breve reconocimiento de que los modelos profundos logran alta exactitud pero con un costo de hardware restrictivo.
  * **Lo que falta:** Validación empírica de cómo la restricción espacial activa influye en la velocidad (FPS) y la tasa de error.
  * **Lo que se pretende hacer (delimitación concreta):** Delimitar el experimento al entrenamiento y prueba controlada de arquitecturas representativas de detección y seguimiento, comparando la condición de escena completa frente a cercos virtuales dinámicos bajo métricas de FPS, uso de recursos y precisión.

---

## 3. Normas Estrictas para la Redacción de TRABAJOS RELACIONADOS

### Principio Fundamental: Argumentación vs. Resumen
> [!CAUTION]
> **TRABAJOS RELACIONADOS NO ES UN CATÁLOGO DE RESÚMENES:**  
> Está estrictamente prohibido redactar *"El autor A hizo X. El autor B hizo Y. El autor C hizo Z."*  
> La sección es una **argumentación crítica estructurada por temas, variables y compromisos metodológicos**, construida a partir de la literatura.

### Estructura del Párrafo Efectivo (4 Pasos Obligatorios)
Cada párrafo de la sección de Trabajos Relacionados debe seguir el ciclo:
1. **Idea Principal:** Presentar el tema, variable o patrón metodológico en discusión (ej. encadenamiento de detectores y umbrales temporales; impacto de la resolución en los FPS; uso de ROIs pasivos).
2. **Evidencia:** Integrar **dos o más estudios** del corpus que aborden esa técnica.
3. **Comparación / Contraste:** Contrastar acuerdos, discrepancias metodológicas, diferencias en datasets o disparidades en resultados (ej. contrastar la validación rigurosa de Li y Huang frente a las pruebas cualitativas de Shanmughapriya o Zhang).
4. **Conexión:** Explicar qué significa esa evidencia para el problema de investigación del presente artículo y cómo justifica la propuesta de cercos virtuales dinámicos.

### Organización Lógica de la Sección
* **Estructura Temática (Recomendada):**
  * *Eje 1: Modelos de detección de merodeo basados en reglas temporales y rastreo continuo* (Shanmughapriya et al., Zhang et al., Li y Huang, Waddenkery y Soma).
  * *Eje 2: Compromiso entre resolución de imagen, profundidad de extracción y degradación de FPS* (Li y Huang, Zhang et al., Jiménez-Frías et al.).
  * *Eje 3: Mecanismos de delimitación espacial, polígonos virtuales y regiones de interés (ROIs)* (Fedosov et al., Vu et al., Yang et al., Jeoung et al., Zhao et al.).
  * *Eje 4: Síntesis comparativa mediante tabla consolidada* (Tabla con los 11 estudios primarios).
  * *Eje 5: Cierre argumentativo y vacío de investigación:* Demostrar que todos los estudios previos ejecutan el recorte o la evaluación del polígono **después** de procesar la imagen completa, sin aliviar la inferencia de la red neuronal.

---

## 4. Qué NO Hacer (Errores Prohibidos)
1. **No usar dos puntos (`:`) para definir o introducir un tema:** Queda estrictamente prohibido emplear los dos puntos para definir conceptos o introducir enumeraciones temáticas (ej. evitar *"abordan tres líneas principales: la identificación..."*). Toda definición o introducción temática debe integrarse mediante conectores gramaticales fluidos en prosa continua.
2. **No resumir un artículo por párrafo:** Agrupar siempre por ideas y comparar hallazgos.
2. **No colocar detalles del protocolo de búsqueda PRISMA en el cuerpo de Trabajos Relacionados:** La descripción de cómo se cribaron los 492 registros en Scopus/WoS corresponde a un protocolo metodológico de revisión sistemática, no al análisis del estado del arte de un paper regular.
3. **No afirmar un vacío de conocimiento sin evidencia:** Todo vacío debe desprenderse lógicamente de las limitaciones reportadas en la literatura previa analizada.
4. **No usar la palabra "análisis" para referirse a la introducción:** En la introducción no se hace análisis de datos propios; se contextualiza y se justifica el estudio.
5. **No confundir actualidad con calidad:** Un paper del 2026 no es superior a uno de 2021 solo por su año; debe evaluarse su rigor experimental y transparencia en las métricas.

---

## 5. Normas Específicas para la Sección 3 (Desarrollo / Materiales y Métodos)
Para la redacción de la Sección 3 sobre el manuscrito activo en LaTeX (`ARTICULO/EscritoU1_Grupo2_Celi_Hinojoza.tex`), consultar la guía dedicada [guia_desarrollo_espe.md](guia_desarrollo_espe.md) y la bitácora técnica destilada [desarrollo_sistema_historias.md](desarrollo_sistema_historias.md), donde se consolidan las reglas de la Unidad 2, el esquema de cinco pasos de Materiales y Métodos y las diez reglas para figuras e ilustraciones.
