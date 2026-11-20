# Catálogo Técnico y Bibliográfico del Corpus Cerrado (Investigación V.I - ESPE)

Este documento constituye el **índice destilado de referencia única** para la redacción y revisión del manuscrito científico:
> **"Evaluación de cercos virtuales dinámicos para la detección de merodeo peatonal y trayectorias recurrentes mediante visión artificial en videovigilancia inteligente"**  
> **Autores:** Denilson Celi y Raúl Hinojoza (Universidad de las Fuerzas Armadas ESPE)

> [!CAUTION]
> **REGLA DE OPTIMIZACIÓN DE TOKENS Y CORPUS CERRADO:**  
> El agente **NO** debe leer los 21 archivos PDF crudos ni el archivo Excel `T4_Grupo2_Celi_Hinojoza.xlsx` en cada sesión de trabajo. Toda la información paramétrica, métricas, datasets, resoluciones, manejo de regiones de interés (ROI) y citas autorizadas se encuentra consolidada en este documento. Solo se permite citar los estudios listados a continuación.

---

## 1. Síntesis Oficial del Flujo PRISMA 2020 (Figura 1 del Manuscrito)

* **Referencia Metodológica:** Page et al. (2021) `\cite{page2021}` - *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ 372, n71 (2021). DOI: 10.1136/bmj.n71*
* **Conteo Oficial (Exclusivo para la Figura 1, prohibido narrar estos números en el texto de Trabajos Relacionados):**
  * **Identificación:** 492 registros recuperados de bases de datos (Web of Science: 276, IEEE Xplore: 116, Scopus: 100).
  * **Cribado inicial (automatizado/administrativo):** 278 registros excluidos (27 duplicados, 1 sin DOI, 250 por filtros de año e idioma).
  * **Cribado por título y resumen:** 214 registros evaluados $\rightarrow$ 129 excluidos.
  * **Evaluación de idoneidad a texto completo:** 85 artículos leídos $\rightarrow$ 65 excluidos (Criterio 1: 19, Criterio 2: 14, Criterio 3: 25, Sin relación directa: 7).
  * **Inclusión final:** 20 estudios incluidos en la síntesis cualitativa y comparativa del artículo.

---

## 2. Estudios de Contexto, Surveys y Antecedentes (Macro / Introducción y Marco Conceptual)

### 1. Choudhry et al. (2023) — `\cite{choudhry2023}`
* **Cita BibTeX / LNCS:** Choudhry, N., Abawajy, J., Huda, S., Rao, I.: *A Comprehensive Survey of Machine Learning Methods for Surveillance Videos Anomaly Detection*. IEEE Access **11**, 114680–114713 (2023). DOI: `10.1109/ACCESS.2023.3321800`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/A_Comprehensive_Survey_of_Machine_Learning_Methods_for_Surveillance_Videos_Anomaly_Detection.pdf`
* **Aporte Clave:** Survey exhaustivo sobre detección de anomalías en videovigilancia. Documenta la transición desde métodos clásicos (descriptores manuales HOG, modelos gaussianos mixtos GMM, vulnerables a oclusiones, cambios de iluminación, ángulos de cámara y calibraciones complejas) hacia aprendizaje profundo (CNN 2D/3D, RNN, Autoencoders y GANs que modelan la normalidad sin etiquetado masivo). Señala la sobrecarga computacional en tiempo real al procesar escenas completas.

### 2. Mehmood (2021) — `\cite{mehmood2021}`
* **Cita BibTeX / LNCS:** Mehmood, A.: *Abnormal Behavior Detection in Uncrowded Videos with Two-Stream 3D Convolutional Neural Networks*. Applied Sciences **11**(8), 3523 (2021). DOI: `10.3390/app11083523`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/applsci-11-03523-v2.pdf`
* **Arquitectura y Método:** Red convolucional 3D de dos ramas (Two-Stream 3D-CNN) que combina información espacial (RGB) y temporal (flujo óptico) preprocesando cuadros para reducir carga.
* **Métricas y Evaluación:** Exactitud desglosada por clase de **98.5 %** separando entrenamiento y validación sobre conjuntos de datos de vigilancia no multitudinarios.
* **Aporte Conceptual:** Explica la ineficiencia de los operadores humanos en monitoreo prolongado por la baja frecuencia natural de eventos anómalos y define el merodeo como patrón espacio-temporal observable.

### 3. Wahyono et al. (2023) — `\cite{wahyono2023}`
* **Cita BibTeX / LNCS:** Wahyono, Harjoko, A., Dharmawan, A., Adhinata, F.D., Kosala, G., Jo, K.-H.: *Loitering Detection Using Spatial-Temporal Information for Intelligent Surveillance Systems on a Vision Sensor*. Journal of Sensor and Actuator Networks **12**(1), 9 (2023). DOI: `10.3390/jsan12010009`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/jsan-12-00009-v2.pdf`
* **Aporte Clave:** Contextualiza la adopción de los Sistemas Inteligentes de Vigilancia (ISS) para detectar anomalías con intervención humana mínima. Analiza la detección de merodeo combinando el dominio espacial (posición del sujeto) y el dominio temporal (duración del evento), evidenciando degradación ante cambios bruscos de iluminación y oclusiones cuando se emplean sustracciones de fondo clásicas (GMM/HOG).

### 4. Nayak et al. (2019) / ICTACS — `\cite{nayak2019}`
* **Cita BibTeX / LNCS:** Nayak, R., Behera, M.M., Girish, V., Pati, U.C., Das, S.K.: *Deep Learning Based Loitering Detection System Using Multi-Camera Video Surveillance Network*. In: 2019 IEEE International Symposium on Smart Electronic Systems (iSES), pp. 215–220 (2019). DOI: `10.1109/iSES47678.2019.00055`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/ICTACS.pdf`
* **Aporte Clave:** Ilustra las fases iniciales de aplicación del aprendizaje profundo en analítica de video mediante arquitecturas convolucionales combinadas con algoritmos de rastreo cuadro a cuadro en redes multicámara.

### 5. Vinod et al. (2024) — `\cite{vinod2024}`
* **Cita BibTeX / LNCS:** Vinod, J., T M, D., Rajesh, R.: *Interactive YOLO-based Object Detection using a Polygonal Region of Interest for Airborne Surveillance Applications*. In: 2024 IEEE Space, Aerospace and Defence Conference (SPACE), pp. 901–905 (2024). DOI: `10.1109/SPACE63117.2024.10668012`
* **Aporte Clave:** Evidencia que las arquitecturas convolucionales que operan sobre la totalidad de la escena visual procesan ruido de fondo y zonas sin interés, generando sobrecarga en consumo de CPU, GPU, memoria y energía; propone regiones de interés poligonales interactivas con YOLO en vigilancia aérea.

### 6. Cho & Kang (2025) — `\cite{cho2025}`
* **Cita BibTeX / LNCS:** Cho, J., Kang, Y.: *Context-Aware Anomaly Detection of Pedestrian Trajectories in Urban Back Streets Using a Variational Autoencoder*. ISPRS International Journal of Geo-Information **14**(11), 438 (2025). DOI: `10.3390/ijgi14110438`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/Context-Aware_Anomaly_Detection_of_Pedestrian_Traj.pdf`
* **Aporte Clave:** Empleo de Autoencoders Variacionales (VAE) para modelar trayectorias peatonales normales en callejones urbanos y detectar trayectorias repetitivas o anómalas sin requerir etiquetado supervisado exhaustivo.

### 7. Jeoung et al. (2026) — `\cite{jeoung2026}`
* **Cita BibTeX / LNCS:** Jeoung, J., Hong, T., Park, J., Jeong, K.: *Automatic discovery of semantic ROIs for vision-based occupancy analysis in corridors*. Building and Environment **298**, 114656 (2026). DOI: `10.1016/j.buildenv.2026.114656`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/1-s2.0-S0360132326004610-main.pdf`
* **Arquitectura:** YOLO11m + BoT-SORT + Modelos Gaussianos Mixtos (GMM) + Diagramas de Voronoi.
* **Aporte Clave:** Define y modela las trayectorias recurrentes y áreas de transición funcional a partir de los puntos iniciales, finales y paradas reiteradas en pasillos. Sin embargo, el descubrimiento de ROIs semánticos ocurre *post-rastreo* tras haber procesado toda la escena con YOLO11m y BoT-SORT.

---

## 3. Estudios Primarios de Trabajos Relacionados: Eje 1 y Eje 2 (Detección de Merodeo, Rastreo y Costo Computacional - Tabla 1)

### 8. Shanmughapriya et al. / M, S. et al. (2022) — `\cite{m2022}`
* **Cita BibTeX / LNCS:** M, S., S, G., Bharathy, S.: *Loitering Detection in Home Surveillance System*. In: 2022 10th International Conference on Emerging Trends in Engineering and Technology - Signal and Information Processing (ICETET-SIP-22), pp. 1–6 (2022). DOI: `10.1109/ICETET-SIP-2254415.2022.9791651`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/m2022.pdf`
* **Arquitectura y Regla:** YOLOv3 + DeepSORT + Haar Cascade en vigilancia residencial. Declara merodeo cuando un mismo ID rastreado supera los **60 segundos** de permanencia continua.
* **Métricas y Limitación Crítica:** No reporta métricas de exactitud ni tasa de falsas alarmas sobre datasets anotados; solo mide tiempo de respuesta en fotogramas consecutivos en vivo (~1.8 s por cuadro / ~0.55 FPS), procesando toda la escena.

### 9. Zhang et al. (2023) — `\cite{zhang2023}`
* **Cita BibTeX / LNCS:** Zhang, Y., Wang, J., Wang, X., Wang, Y., Yu, S.: *Research and Application of Loitering Detection Based on Deep Learning*. In: 2023 10th International Conference on Dependable Systems and Their Applications (DSA), pp. 339–346 (2023). DOI: `10.1109/DSA59317.2023.00048`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/Research-and-Application-of-Loitering-Detection-Based-on-Deep-Learning.pdf`
* **Arquitectura y Regla:** Sistema JYLD con detector compacto **YOLOA-S** y rastreador **JYTracker**. Combina tiempo de estancia con distancia acumulada en píxeles y ángulos de giro superiores a $90^\circ$ y $160^\circ$.
* **Métricas para Tabla 1 (Dataset MOT20):**
  * Resolución $512 \times 928\text{ px}$ $\rightarrow$ **MOTA: 86.7 %**, **Velocidad: 20.5 FPS**.
  * Resolución $800 \times 1440\text{ px}$ $\rightarrow$ **MOTA: 89.3 %**, **Velocidad: 10.8 FPS** (caída del 47.3 % en FPS al subir la resolución con el mismo rastreador).
* **Limitación Crítica:** La evaluación del merodeo en sí fue solo visual/cualitativa sin reportar exactitud ni tasa de falsos positivos de merodeo en un dataset anotado.

### 10. Li & Huang (2024) [Baseline Principal] — `\cite{li2024}`
* **Cita BibTeX / LNCS:** Li, H., Huang, X.: *Spatiotemporal heterogeneous information fusion model for loitering anomaly detection*. Signal, Image and Video Processing **18**(8–9), 5733–5742 (2024). DOI: `10.1007/s11760-024-03267-1`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/Spatiotemporal-heterogeneous-information-fusion-model-for-loitering-anomaly-detection.pdf`
* **Arquitectura y Regla:** Detector **YOLOX** + rastreador con descriptores de siluetas de marcha (Gait ResNet) + criterio de desvío angular ($\le 135^\circ$).
* **Métricas de Merodeo (Dataset IITB-Corridor):** Exactitud de **87.4 %** en detección de merodeo (superando el 80.2 % de MPED-RNN).
* **Métricas para Tabla 1 (Dataset MOT17, Resolución fija $1088 \times 608\text{ px}$, Detector fijo YOLOX):**
  * `YOLOX + ByteTrack` (asociación cinemática ligera sin ReID pesado): **MOTA: 76.7 %**, **Velocidad: 29.6 FPS**.
  * `YOLOX + StrongSORT` (con extracción de apariencia): **MOTA: 77.1 %**, **Velocidad: 7.5 FPS**.
  * `YOLOX + BoT-SORT` (con extracción de apariencia): **MOTA: 78.5 %**, **Velocidad: 4.5 FPS** (caída de hasta 84.8 % en FPS frente a ByteTrack).
  * `YOLOX + Siluetas de marcha (Gait)`: **MOTA: 78.0 %**, **Velocidad: 10.1 FPS**.
* **Limitación Crítica:** Calibró los umbrales angulares directamente sobre las secuencias de prueba (sesgo de ajuste manual) y procesa siempre el fotograma completo.

### 11. Jiang et al. (2022) — `\cite{jiang2022}`
* **Cita BibTeX / LNCS:** Jiang, Z., Song, G., Qian, Y., Wang, Y.: *A deep learning framework for detecting and localizing abnormal pedestrian behaviors at grade crossings*. Neural Computing and Applications **34**(24), 22099–22113 (2022). DOI: `10.1007/s00521-022-07660-0`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/jiang2022.pdf`
* **Arquitectura y Métricas:** Estimación de esqueletos con AlphaPose, Pose Flow y **MPED-RNN** en cruces ferroviarios. En la comparativa sobre IITB-Corridor alcanza **80.2 %** de exactitud y presenta fallos cuando el peatón merodea desplazándose en sentido opuesto.

### 12. Waddenkery & Soma (2024) — `\cite{waddenkery2024}`
* **Cita BibTeX / LNCS:** Waddenkery, N., Soma, S.: *Loitering Based Human Crime Detection in Video Surveillance using Beluga Whale Adam Dingo Optimizer and Deep Convolutional Neural Network*. The International Arab Journal of Information Technology **21**(3) (2024). DOI: `10.34028/iajit/21/3/1`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/Loitering-Based-Human-Crime-Detection-in-Video-Surveillance-using-Beluga-Whal.pdf`
* **Arquitectura y Métricas:** DCNN optimizada con *Beluga Whale Adam Dingo Optimizer* (BWADO). Evalúa sobre **UCF-Crime** con validación cruzada de 10 pliegues (*10-fold cross-validation*), alcanzando **99.76 %** de exactitud sobre el fotograma completo.

---

## 4. Estudios Primarios de Trabajos Relacionados: Eje 3 (Delimitación Espacial y Regiones de Interés ROIs - Tabla 2)

### 13. Fedosov et al. (2021) — `\cite{fedosov2021}`
* **Cita BibTeX / LNCS:** Fedosov, V.P., Ibadov, S.R., Ibadov, R.R., Kucheryavenko, S.V.: *Method For Detecting Violation at a Pedestrian Crossing Using a Convolutional Neural Network*. In: 2021 Radiation and Scattering of Electromagnetic Waves (RSEMW), pp. 451–454 (2021). DOI: `10.1109/RSEMW52378.2021.9494089`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/fedosov2021.pdf`
* **Datos para Tabla 2:**
  * **Arquitectura:** YOLOv3
  * **Delimitación espacial:** Cruce peatonal manual fijo (línea estática)
  * **Precisión o exactitud:** 31–33 % AP
  * **FPS:** No reporta
* **Limitación:** Ejecuta YOLOv3 sobre todo el fotograma y recién después verifica la línea fija.

### 14. Vu et al. (2026) — `\cite{vu2026}`
* **Cita BibTeX / LNCS:** Vu, T.C., Nguyen, D.T., Dinh, L.Q., Nguyen, M.D., Setiadi, D.R.I.M., Nguyen, M.T.: *Deep-Learning-Based Multi-Camera Framework for Indoor Human Detection and Presence Management*. Future Internet **18**(8), 435 (2026). DOI: `10.3390/fi18080435`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/futureinternet-18-00435-v2.pdf`
* **Datos para Tabla 2:**
  * **Arquitectura:** YOLOv11 (YOLOv11n), DeepSORT (más SCRFD para rostros)
  * **Delimitación espacial:** Polígonos virtuales fijos
  * **Precisión o exactitud:** 66.0 % mAP
  * **FPS:** 10.6 FPS
* **Limitación:** Los polígonos virtuales son estáticos y filtran las cajas delimitadoras *después* de haber inferido sobre toda la imagen; sufre omisiones ante cruces simultáneos, sombras y oclusiones.

### 15. Lee & Park (2026) — `\cite{lee2026}`
* **Cita BibTeX / LNCS:** Lee, Y.H., Park, M.: *A Real-Time Pedestrian Situation Detection Method Using CNN and DeepSORT with Rule-Based Analysis for Autonomous Mobility*. Electronics **15**(3), 532 (2026). DOI: `10.3390/electronics15030532`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/electronics-15-00532-v2.pdf`
* **Datos para Tabla 2:**
  * **Arquitectura:** YOLOv12, DeepSORT
  * **Delimitación espacial:** Región de interés calibrada (transformación geométrica de perspectiva para estimar distancia)
  * **Precisión o exactitud:** 96.6 %
  * **FPS:** 17.2 FPS
* **Limitación:** Evalúa la región de interés calibrada *post-detección* sobre el fotograma completo. *(Nota docente I.4: Prohibido citar estas métricas en la Introducción; uso exclusivo en Trabajos Relacionados).*

### 16. Zhao et al. (2025) — `\cite{zhao2025}`
* **Cita BibTeX / LNCS:** Zhao, A., Zhao, Y., Zheng, Q.: *Robust Pedestrian Detection and Intrusion Judgment in Coal Yard Hazard Areas via 3D LiDAR-Based Deep Learning*. Sensors **25**(18), 5908 (2025). DOI: `10.3390/s25185908`
* **Archivo Fuente:** `ARTICULOS-INVESTIGACION-PREVIA/sensors-25-05908.pdf`
* **Datos para Tabla 2:**
  * **Arquitectura:** EFT-RCNN (3D LiDAR)
  * **Delimitación espacial:** Área de peligro punto-región (juicio jerárquico en nubes de puntos 3D)
  * **Precisión o exactitud:** 92.9 %
  * **FPS:** 28.56 FPS
* **Limitación:** Inmune a cambios de iluminación, pero exige sensores LiDAR 3D costosos y especializados, ajenos a las cámaras ópticas estándar de videovigilancia. *(Uso exclusivo en Trabajos Relacionados).*

### 17. Jiménez-Frías et al. (2026) — `\cite{jimenez2026}`
* **Cita BibTeX / LNCS:** Jiménez-Frías, G.A., Hernandez-Lopez, F.J., Batard, T., Múniz-Sánchez, V., Hayet, J.-B., Forti-Sosa, S., Pérez-Pech, E.: *Improving the Automatic Counting in a Region of Interest in Videos of Urban Traffic Taken by Drones Using Video Stabilization*. Computación y Sistemas **30**(1) (2026). DOI: `10.13053/CyS-30-1-6328`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/Improving_the_Automatic_Counting_in_a_Region_of_In.pdf`
* **Arquitectura y Limitación:** Estabilización homográfica RANSAC + YOLOv4 + DeepSORT para conteo dentro de un ROI en video aéreo 4K de drones; procesa el fotograma completo antes del conteo en el ROI, operando a apenas **3.27 FPS**.

### 18. Yang et al. (2024) — `\cite{yang2024}`
* **Cita BibTeX / LNCS:** Yang, X., Li, J.Q., Zhan, Y., Yu, W.: *Real-time automated deep learning based railroad trespassing violation detection and tracking at highway-rail grade crossing*. Intelligent Transportation Infrastructure **3**, liae003 (2024). DOI: `10.1093/iti/liae003`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/Real-time-automated-deep-learning-based-railroad-trespassing-violation-de.pdf`
* **Arquitectura y Limitación:** Máscara estática HSV + YOLOv4 + DeepSORT con 4 cajas fijas en cruces ferroviarios; depende de máscaras estáticas predefinidas sobre la vía sin reajuste dinámico por sesión.

### 19. Thosar et al. (2025) — `\cite{thosar2025}`
* **Cita BibTeX / LNCS:** Thosar, D., Thosar, R., Sharma, L., Chanore, M., Belkhede, P., Pohanerkar, S.: *SmartSurveil: AI-based Intrusion and Suspicious Behavior Detection in CCTV*. In: 2025 3rd DMIHER International Conference on Artificial Intelligence in Healthcare, Education and Industry (IDICAIHEI), pp. 1–6 (2025). DOI: `10.1109/IDICAIHEI65991.2025.11379088`
* **Archivo Fuente:** `ARTICULOS-TRABAJOS-RELACIONADOS/SmartSurveil-AI-based-Intrusion-and-Suspicious-Behavior-Detection-in-CCTV.pdf`
* **Arquitectura y Limitación:** Sistema SmartSurveil (YOLOv8 + MediaPipe Pose) para intrusión y comportamiento sospechoso en CCTV; procesa la estimación de pose sobre el cuadro completo sin recorte espacial efectivo.
