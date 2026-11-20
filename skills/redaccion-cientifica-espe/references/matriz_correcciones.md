# Matriz Integral de Correcciones Docentes

Este documento consolida **todas las observaciones y penalizaciones emitidas por el docente** sobre el manuscrito académico:
> **"Desarrollo de un sistema inteligente de videovigilancia para la detección de merodeo peatonal y trayectorias recurrentes mediante visión artificial y cercos virtuales dinámicos"**  
> Autores: Denilson Celi y Raúl Hinojoza (Universidad de las Fuerzas Armadas ESPE)

Cada observación incluye: penalización en puntos, causa del error, diagnóstico metodológico y la **acción de enmienda obligatoria** que el agente debe ejecutar.

---

## Bloque 1: Criterios Generales y Estructurales

### Corrección G.1: Diferenciación Estricta entre Antecedentes (Introducción) y Trabajos Relacionados (-2 Puntos)
* **Observación docente:**  
  > *"Se debe hacer una diferencia entre antecedentes (introducción) y trabajos relacionados, se carece de esta diferenciación, se debe mejorar todo el contexto de los trabajos relacionados. -2"*
* **Causa del error:**  
  En el borrador original, la Introducción incluía datos empíricos detallados y métricas aisladas de papers particulares (ej. Lee & Park con 96.6% o Zhao con LiDAR), mientras que la sección de Trabajos Relacionados carecía de un análisis crítico profundo de las características técnicas de los modelos.
* **Acción correctiva obligatoria:**
  1. **En Antecedentes (Introducción):** Mantener un enfoque **macro y conceptual**. Se abordan únicamente: la definición del problema en la sociedad, conceptos clave (merodeo, trayectorias recurrentes), la evolución tecnológica general (de descriptores clásicos HOG/GMM a deep learning) y el dilema estructural global. **Queda terminantemente prohibido citar resultados cuantitativos o descripciones pormenorizadas de papers individuales en la Introducción**.
  2. **En Trabajos Relacionados:** Desarrollar un enfoque **micro y comparativo**. Analizar críticamente los estudios primarios contrastando arquitecturas neuronales, protocolos experimentales, métricas de seguimiento (MOTA, IDF1), velocidades (FPS) y manejo espacial.

### Corrección G.2: Criterio de Similitud Académica
* **Observación docente:**  
  > *"Criterio de similitud no evaluado por indisponibilidad de Compilatio."*
* **Impacto:**  
  Cuando el software antiplagio institucional (Compilatio) esté operativo, el texto será sometido a verificación. Toda paráfrasis debe ser genuina, redactada con estructura oracional propia y debidamente atribuida al corpus de 18 artículos para garantizar un índice de similitud cercano a 0%.

---

## Bloque 2: Correcciones Específicas en la INTRODUCCIÓN

### Corrección I.1 (Pág. 1): Delimitación del Merodeo como Patrón Observable (Sin Atribución Delictiva)
* **Observación docente:**  
  > *"Pág. 1, tercer párrafo: delimiten el merodeo como un patrón observable de permanencia o trayectoria. Su detección, por sí sola, no demuestra intención delictiva ni permite concluir que una persona constituye una amenaza."*
* **Texto erróneo previo:**  
  Calificaba el merodeo directamente como actividad predelictiva o afirmaba que el sistema determinaba si el individuo "constituye una amenaza".
* **Acción correctiva obligatoria:**
  * Redefinir el merodeo con estricta neutralidad científica y técnica:
    > *"El merodeo peatonal se define operativamente como un **patrón espacio-temporal observable**, caracterizado por la permanencia prolongada o el desplazamiento reiterado de un individuo dentro de una zona delimitada sin una trayectoria direccional continua aparente. Desde una perspectiva de visión artificial, dicho comportamiento constituye una anomalía cinemática susceptible de detección estadística; no obstante, **su identificación visual por sí sola no evidencia intencionalidad delictiva ni faculta para inferir que el sujeto represente una amenaza directa**, requiriendo su correlación con protocolos contextuales de seguridad."*

### Corrección I.2 (Pág. 2): Moderación Epistémica (*Hedging*) en la Evolución Tecnológica
* **Observación docente:**  
  > *"Pág. 2, párrafo 'Estas limitaciones…': moderen expresiones como 'se solventaron en su gran mayoría' o 'siendo solucionado'."*
* **Causa del error:**  
  Uso de afirmaciones absolutas y triunfalistas contrarias al rigor de la redacción científica.
* **Acción correctiva obligatoria:**
  * Reemplazar por formulaciones cautelosas y matizadas:
    > *"Estas restricciones se mitigaron progresivamente con la adopción del aprendizaje profundo..."*  
    > *"Posteriormente, el empleo de autoencoders y redes generativas antagónicas ofreció una alternativa viable para modelar la normalidad sin requerir anotaciones masivas de video..."*

### Corrección I.3 (Pág. 2): Imprecisión Temporal ("Principio de??")
* **Observación docente:**  
  > *"2.2 principio de??"*
* **Acción correctiva obligatoria:**  
  Sustituir *"En un principio..."* por: *"En las fases iniciales de aplicación del aprendizaje profundo en analítica de video..."*.

### Corrección I.4 (Pág. 2): Eliminación de Trabajos Primarios de los Antecedentes
* **Observación docente:**  
  > *"2.1 fuera de contexto, se debe eliminar / 2.3 esto no es antecedentes, son trabajos relacionados"*
* **Acción correctiva obligatoria:**  
  Eliminar de la Introducción los párrafos de Lee y Park [2] y Zhao et al. [7] con sus métricas (96.6% y 92.9% exactitud). Ambos autores se reubican en Trabajos Relacionados.

### Corrección I.5 (Pág. 2): Corrección Terminológica ("No hay análisis, hay introducción")
* **Observación docente:**  
  > *"2.4 no hay análisis hay introducción"*
* **Acción correctiva obligatoria:**  
  Sustituir *"Este análisis demuestra..."* por: *"Este panorama tecnológico evidencia que los sistemas convencionales enfrentan un dilema estructural..."*.

### Corrección I.6 (Pág. 3): Definición Técnica de lo "Dinámico" en el Cerco Virtual (Objetivo de Investigación)
* **Observación docente:**  
  > *"Pág. 3, objetivo de la investigación: definan qué hace dinámico al cerco virtual: actualización automática de límites, adaptación a trayectorias, frecuencia de actualización u otro mecanismo."*
* **Causa del error:**  
  El término "cerco virtual dinámico" se usaba como una etiqueta genérica sin explicitar su principio funcional de dinamismo.
* **Acción correctiva obligatoria:**
  * Explicitar en la formulación del objetivo y en Trabajos Relacionados el mecanismo que confiere dinamismo al cerco en este estudio (definición y reajuste manual por parte del usuario según los requerimientos de vigilancia de la escena):
    > *"Con el propósito de reducir esta demanda computacional, el objetivo de la presente investigación es evaluar el impacto de los cercos virtuales dinámicos, los cuales permiten al usuario definir y reajustar manualmente los límites del área de interés según los requerimientos de vigilancia de la escena, sobre la precisión de detección y el costo computacional frente al procesamiento de escena completa en modelos orientados al merodeo peatonal."*

---

## Bloque 3: Correcciones Específicas en TRABAJOS RELACIONADOS

### Corrección R.1 (Pág. 4, Párrafo 2): Falacia de Causalidad No Aislada y Conversión Obligatoria a TABLA DE CARACTERÍSTICAS (-1 y -1 Puntos)
* **Observación docente:**  
  > *"Pág. 4, párrafo 2 'Sin embargo, mantener ese rastreo…', Se presenta una explicación causal como si estuviera demostrada. Las comparaciones descritas cambian el rastreador, incorporan extracción de apariencia o aumentan la resolución. Por ello, la caída de FPS no puede atribuirse específicamente a inspeccionar regiones periféricas sin una comparación que aísle esa variable. -1 Revisar la escritura de todo el párrafo 2 que expone una lectura compleja y desordenada, se recomienda hacer una tabla de características con la información indicada. -1 (tabla 1)"*
* **Causa del error:**
  1. *Falsa atribución causal:* Se atribuía la caída de cuadros por segundo (FPS) exclusivamente a la "inspección de regiones periféricas", cuando en realidad los autores comparados (Li y Huang, Zhang et al.) cambiaban de modelo (ByteTrack vs. StrongSORT vs. BoT-SORT), introducían extracción de vectores ReID pesados o aumentaban drásticamente la resolución de entrada (de 512×928 a 800×1440 píxeles). No existía un aislamiento experimental de variables.
  2. *Lectura compleja y desordenada:* El párrafo amontonaba decenas de números, resoluciones, parámetros y porcentajes en un bloque de texto ilegible.


  2. **Reescribir el texto de acompañamiento con rigor analítico:**  
     Redactar un párrafo sintético que introduzca y comente la tabla reconociendo explícitamente los múltiples factores causales:
     > *"Como se sintetiza en la Tabla 1, la literatura evidencia que la velocidad de procesamiento en videovigilancia responde a múltiples variables interdependientes. Por un lado, la incorporación de extracción profunda de características de apariencia (ReID) en arquitecturas como StrongSORT o BoT-SORT incrementa marginalmente la precisión de asociación (MOTA), pero induce caídas de velocidad de hasta un 84.8% frente a esquemas de asociación cinemática liviana como ByteTrack (Li & Huang, 2024). Por otro lado, el incremento en la resolución espacial de entrada penaliza la tasa de cuadros en más de un 47% aun empleando detectores compactos de una sola etapa (Zhang et al., 2023). Este comportamiento demuestra que la sobrecarga computacional no puede atribuirse de forma aislada a la inspección de regiones periféricas, sino a la conjunción entre la resolución procesada, la densidad de los descriptores de apariencia y el análisis indiscriminado del área visual completa."*

---

### Corrección R.2: Inclusión Obligatoria de la Figura del Diagrama de Flujo PRISMA 2020 (-2 Puntos)
* **Observación docente:**  
  > *"No hay la imagen de PRISMA -2"*
* **Causa del error:**  
  Se omitió la figura gráfica del diagrama de flujo de selección bibliográfica.
* **Acción correctiva obligatoria:**
  * Incorporar en la sección de Trabajos Relacionados la **Figura 1: Diagrama de flujo de selección bibliográfica según la metodología PRISMA 2020**, detallando visualmente:
    * *Identificación:* 492 registros recuperados (WoS: 276, IEEE: 116, Scopus: 100).
    * *Cribado inicial:* 278 registros excluidos (27 duplicados, 1 sin DOI, 250 por filtro de idioma/año).
    * *Cribado por título y resumen:* 214 registros evaluados; 129 excluidos.
    * *Idoneidad a texto completo:* 85 artículos leídos a texto completo; 65 excluidos por criterios específicos (C1: 19, C2: 14, C3: 25, sin relación: 7).
    * *Inclusión:* 20 estudios seleccionados (11 primarios analizados a profundidad).

---

### Corrección R.3: Párrafo Resumen Técnico de Características para la Investigación vs. Evaluación Prematura (-2 Puntos)
* **Observación docente:**  
  > *"No hay el párrafo resumen con las características técnicas que se podrían tomar en el desarrollo, en su lugar se indica que 'el presente trabajo evalúa modelos ....'--> Fuera de contexto, ya que no se ha evaluado nada aún. -2"*
* **Causa del error:**
  1. *Falta del párrafo resumen técnico:* No se sintetizaba qué parámetros, arquitecturas o criterios de la literatura orientan la investigación sobre cercos virtuales dinámicos.
  2. *Error de tiempo verbal / Evaluación prematura:* Afirmar en el estado del arte que *"el presente trabajo evalúa modelos..."* es un error de congruencia cronológica, pues en la fase de revisión bibliográfica aún no se han ejecutado los experimentos.
* **Acción correctiva obligatoria:**
  * **ELIMINAR** toda aseveración que hable de evaluaciones ya concluidas o en curso en el estado del arte, así como menciones a un aplicativo de software (mantener el enfoque 100% en la investigación).
  * **INSERTAR EL PÁRRAFO DE CIERRE EN PROSA FLUIDA (SIN LISTAS NI DOS PUNTOS):**
    > *"A partir de la evidencia expuesta y de los resultados sintetizados en las Tablas 1 y 2, se observa que equilibrar la precisión en la detección del merodeo con el costo computacional requiere articular componentes específicos en cada fase del análisis visual. En el seguimiento peatonal, resulta conveniente emplear detectores de una sola etapa de la familia YOLO junto con algoritmos de rastreo livianos como ByteTrack o DeepSORT [2, 12, 15, 18], evitando extractores pesados de apariencia en toda la escena que reducen de forma pronunciada los cuadros por segundo [12]. Para superar la limitación de las zonas fijas que solo filtran resultados después de procesar toda la imagen [2, 8, 15], se plantea evaluar cercos virtuales dinámicos que permitan al usuario definir y reajustar manualmente los límites del área de interés según los requerimientos de vigilancia de la escena, acotando la detección únicamente a dicha región activa. Finalmente, dentro del área delimitada se pueden integrar criterios de tiempo de permanencia y cambios de dirección para identificar el merodeo [10, 12, 13, 18], tomando las métricas reportadas por Li y Huang [12] como línea base de referencia sobre conjuntos de datos como IITB-Corridor, MOT17 o MOT20 [12, 18] para futuras pruebas de precisión y costo computacional."*

---

### Corrección R.4: Eliminación de la Narrativa de Conteo PRISMA del Cuerpo del Texto
* **Observación docente:**  
  > *"3.1 eliminar"* (sobre la descripción paso a paso de los 492 registros en texto).
* **Acción correctiva obligatoria:**  
  Eliminar el texto narrativo de conteo administrativo. Toda la cuantificación de registros se traslada a la **Figura de PRISMA**.

### Corrección R.5: Justificación del Baseline de Li y Huang
* **Observación docente:**  
  > *"3.2 Aporta si se va a tomar como referencia de evaluación mas adelante."*
* **Acción correctiva obligatoria:**  
  Explicitar que el modelo de Li y Huang (2024) es el benchmark de comparación directa para el futuro desarrollo.

### Corrección R.6: Contextualización Previa a la Tabla de Estudios
* **Observación docente:**  
  > *"4.1 mejorar el contexto o hacer una tabla comparativa para que se explique mejor."*
* **Acción correctiva obligatoria:**  
  Enriquecer el párrafo que introduce la síntesis de los 11 estudios primarios, conectándolo con los ejes temáticos analizados.

### Corrección R.7: Racionalización de Menciones a YOLO
* **Observación docente:**  
  > *"4.2 arriba tambien se habla de la herramienta Yolo."*
* **Acción correctiva obligatoria:**  
  Evitar reiteraciones dispersas de modelos YOLO; unificar su discusión técnica en el compromiso entre precisión de detección y carga del rastreador asociado.
