# Corpus de Literatura Científica Autorizada (Corpus Cerrado)

Este documento constituye el **único catálogo autorizado de literatura científica** para el proyecto de investigación:
> **"Desarrollo de un sistema inteligente de videovigilancia para la detección de merodeo peatonal y trayectorias recurrentes mediante visión artificial y cercos virtuales dinámicos"**
> Autores del proyecto: Denilson Celi y Raúl Hinojoza (Universidad de las Fuerzas Armadas ESPE).

Cualquier cita, referencia o comparación en el texto redactado por el agente **DEBE provenir exclusivamente de esta lista de 18 artículos**. Queda estrictamente prohibido inventar o citar fuentes externas no listadas aquí.

---

## Bloque 1: Artículos de Investigación Previa (7 Artículos)
Ubicación: `REDACCION-INTRODUCCION/ARTICULOS-INVESTIGACION-PREVIA`

### 1. Choudhry et al. (2023)
* **Autores:** Noman Choudhry, Jemal Abawajy, Morshed U. Chowdhury, Zahid Rao.
* **Título:** *A Comprehensive Survey of Machine Learning Methods for Surveillance Videos Anomaly Detection*.
* **Revista:** IEEE Access, Vol. 11, pp. 114680–114713, 2023. DOI: 10.1109/ACCESS.2023.3321800.
* **Aporte clave:** Taxonomía exhaustiva de métodos de detección de anomalías en video. Evidencia la transición desde características manuales (HOG, descriptores espaciotemporales, modelos gaussianos mixtos) hacia redes neuronales profundas (CNN 3D, RNN, autoencoders, GANs).
* **Limitación reportada:** La sobrecarga computacional de inferencia global sobre cuadro completo y las operaciones recurrentes hacen inviable el procesamiento a gran escala en tiempo real en hardware convencional.
* **Uso en el paper:** Antecedentes de la Introducción (evolución tecnológica del campo de videovigilancia inteligente) y justificación de la necesidad de reducción computacional.

### 2. Lee & Park (2026)
* **Autores:** Yong-Hwan Lee, Min-Kyu Park.
* **Título:** *A Real-Time Pedestrian Situation Detection Method Using CNN and DeepSORT with Rule-Based Analysis for Autonomous Mobility*.
* **Revista:** Electronics, Vol. 15, No. 3, 532, 2026. DOI: 10.3390/electronics15030532.
* **Aporte clave:** Integración de YOLOv12, DeepSORT y análisis basado en reglas lógicas con calibración de cámara para detectar peatones pequeños a grandes distancias. Define una Región de Interés (ROI) estática para filtrar detecciones.
* **Métricas:** 96.6% de precisión global y velocidad de procesamiento de 17.2 FPS.
* **Limitación:** El ROI es estático y se evalúa post-detección en cuadro completo; no restringe la carga de inferencia del modelo neuronal.
* **Uso en el paper:** Sección de Trabajos Relacionados (enfoques de ROI y análisis de reglas). *Nota: NO debe colocarse con métricas numéricas en la Introducción.*

### 3. Mehmood (2021)
* **Autores:** Arif Mehmood.
* **Título:** *Abnormal Behavior Detection in Uncrowded Videos with Two-Stream 3D Convolutional Neural Networks*.
* **Revista:** Applied Sciences, Vol. 11, No. 8, 3523, 2021. DOI: 10.3390/app11083523.
* **Aporte clave:** Red convolucional 3D de dos ramas (two-stream 3D-CNN) para capturar características espaciales y de flujo óptico temporal simultáneamente en escenas poco concurridas.
* **Limitación:** El cálculo continuo de flujo óptico en escena completa es computacionalmente demandante; presenta inconsistencias en la discriminación de trayectorias complejas.
* **Uso en el paper:** Antecedentes de la Introducción (definición de merodeo como permanencia prolongada sin propósito evidente y costo computacional de flujos espaciotemporales).

### 4. Wahyono et al. (2023)
* **Autores:** Wahyono, Agus Harjoko, Agfianto Eko Dharmawan, Fajar Dwi Adhinata, Gede Putra Kusuma, Kang-Hyun Jo.
* **Título:** *Loitering Detection Using Spatial-Temporal Information for Intelligent Surveillance Systems on a Vision Sensor*.
* **Revista:** Journal of Sensor and Actuator Networks (JSAN), Vol. 12, No. 1, 9, 2023. DOI: 10.3390/jsan12010009.
* **Aporte clave:** Modelo espaciotemporal para detección de merodeo utilizando sensores de visión y modelado de trayectorias.
* **Limitación:** Severa degradación de precisión ante oclusiones y cambios de iluminación; restringido empíricamente a escenarios de una sola persona o baja concurrencia.
* **Uso en el paper:** Introducción (definición de merodeo y limitación de robustez frente a variables de confusión visual).

### 5. Zhao et al. (2025)
* **Autores:** Anqi Zhao, Yuan Zhao, Qinghai Zheng.
* **Título:** *Robust Pedestrian Detection and Intrusion Judgment in Coal Yard Hazard Areas via 3D LiDAR-Based Deep Learning*.
* **Revista:** Sensors, Vol. 25, No. 18, 5908, 2025. DOI: 10.3390/s25185908.
* **Aporte clave:** Juicio jerárquico punto-región en nubes de puntos 3D LiDAR para delimitar zonas peligrosas en patios industriales de carbón.
* **Métricas:** 92.9% de exactitud y 28.56 FPS en pruebas de campo.
* **Limitación:** Requiere sensores LiDAR de alto costo y el procesamiento volumétrico tridimensional no es directamente trasladable a cámaras de videovigilancia convencionales CCTV.
* **Uso en el paper:** Trabajos Relacionados (delimitación geométrica de áreas de peligro e intrusión).

### 6. Al-Dhamari et al. / ICTACS
* **Título:** *Deep Hybrid Architecture for Suspicious Action Detection in Video Surveillance*.
* **Enfoque:** Arquitecturas híbridas profundas (CNN + LSTM/GRU) para modelar dependencias secuenciales en conductas sospechosas.
* **Uso en el paper:** Antecedentes de redes secuenciales para comportamiento anómalo.

### 7. Context-Aware Anomaly Detection of Pedestrian Trajectories
* **Título:** *Context-Aware Anomaly Detection of Pedestrian Trajectories*.
* **Enfoque:** Análisis de trayectorias recurrentes y modelos conscientes del contexto espacial (zonas funcionales de transición).
* **Uso en el paper:** Fundamentación conceptual del análisis de trayectorias repetitivas para inferir áreas de transición en la imagen.

---

## Bloque 2: Artículos de Trabajos Relacionados (11 Artículos Primarios)
Ubicación: `REDACCION-INTRODUCCION/ARTICULOS-TRABAJOS-RELACIONADOS`

### 8. Fedosov et al. (2021)
* **Referencia:** Fedosov, V.P., Ibadov, S.R., Ibadov, R.R., Kucheryavenko, S.V. (2021). *Method For Detecting Violation at a Pedestrian Crossing Using a Convolutional Neural Network*. IEEE RSEMW.
* **Arquitectura:** YOLOv3 con cinemática de frenado de vehículos.
* **Manejo espacial:** Segmentación estática manual de paso de cebra; inferencia en cuadro completo.
* **Métricas/Hallazgos:** No reporta métricas de validación propias sobre merodeo; utiliza precisión externa de 31–33% AP. Inferencia en escena completa.

### 9. Jiang et al. (2022)
* **Referencia:** Jiang, Z., Song, G., Qian, Y., Wang, Y. (2022). *A deep learning framework for detecting and localizing abnormal pedestrian behaviors at grade crossings*. Neural Computing and Applications, 34(24), 22099–22113.
* **Arquitectura:** AlphaPose + Pose Flow + MPED-RNN.
* **Manejo espacial:** Escena completa; ventana de 12 cuadros; umbral de error cuadrático medio (MSE > 0.15).
* **Métricas:** AUC 0.82, 30.16 FPS. 0% de detección ante merodeo en sentido opuesto al flujo habitual.

### 10. Shanmughapriya et al. / M et al. (2022)
* **Referencia:** M, S., S, G., Bharathy, S. (2022). *Loitering Detection in Home Surveillance System*. IEEE ICETET-SIP-22.
* **Arquitectura:** YOLOv3 + DeepSORT + Haar Cascade.
* **Manejo espacial:** Cuadro completo a resolución 8 MP; umbral temporal simple (ID > 60 segundos).
* **Métricas:** Velocidad muy baja (0.55–0.59 FPS), latencia de 3 s; no reporta métricas cuantitativas formales de exactitud sobre datasets anotados.

### 11. Zhang et al. (2023)
* **Referencia:** Zhang, Y., Wang, J., Wang, X., Wang, Y., Yu, S. (2023). *Research and Application of Loitering Detection Based on Deep Learning*. IEEE DSA.
* **Arquitectura:** YOLOA-S + JYTracker + heurísticas manuales de trayectoria.
* **Manejo espacial:** Cuadro completo; tiempo de permanencia > 300 s, distancia acumulada en píxeles y giros de 90° y 160°.
* **Métricas:** AP 41.1%, MOTA 89.3%, 10.8 FPS; no reporta matriz de confusión ni métricas del evento de merodeo aisladamente. Caída de velocidad del 47.3% al subir resolución.

### 12. Li & Huang (2024) [ESTUDIO CANÓNICO DE COMPARACIÓN]
* **Referencia:** Li, H., Huang, X. (2024). *Spatiotemporal heterogeneous information fusion model for loitering anomaly detection*. Signal, Image and Video Processing, 18(8–9), 5733–5742.
* **Arquitectura:** YOLOX + rastreador de marcha (gait ResNet) + regla de desplazamiento angular adaptativo.
* **Manejo espacial:** Inferencia en cuadro completo; filtro angular post-rastreo ($\le 135^\circ$).
* **Métricas:** En dataset IITB-Corridor: exactitud 87.4%, precisión 95.4%, recall 90.0%. En MOT17: MOTA 78.0%, IDF1 83.2% a 10.1 FPS (caída del 65.9% de velocidad frente a ByteTrack a 29.6 FPS).
* **Importancia:** Estudio de referencia clave para validar la caída drástica de FPS por extracción profunda de apariencia en cuadro completo.

### 13. Waddenkery & Soma (2024)
* **Referencia:** Waddenkery, N., Soma, S. (2024). *Loitering Based Human Crime Detection in Video Surveillance using Beluga Whale Adam Dingo Optimizer and Deep Convolutional Neural Network*. IAJIT, 21(3).
* **Arquitectura:** SQA + DeepSORT + DCNN optimizado con algoritmo metaheurístico (Beluga Whale Adam Dingo Optimizer).
* **Manejo espacial:** Sin cercos virtuales; filtro cefálico de 500 cuadros sobre encuadre global.
* **Métricas:** Exactitud 99.76%, AUC 0.99, tiempo de procesamiento 1.78 s por evento sobre resoluciones submuestreadas.

### 14. Yang et al. (2024)
* **Referencia:** Yang, X., Li, J.Q., Zhan, Y., Yu, W. (2024). *Real-time automated deep learning based railroad trespassing violation detection and tracking at highway-rail grade crossing*. Intelligent Transportation Infrastructure, 3, liae003.
* **Arquitectura:** Máscara de color HSV + YOLOv4 + DeepSORT.
* **Manejo espacial:** 4 cajas fijas delimitadas manualmente post-rastreo sobre vías férreas.
* **Métricas:** Precisión 95.6%, F1-score 94.4%, 43.2–654.5 FPS según resolución de recorte.

### 15. Thosar et al. (2025)
* **Referencia:** Thosar, D., Thosar, R., Sharma, L., Chanore, M., Belkhede, P., Pohanerkar, S. (2025). *SmartSurveil: AI-based Intrusion and Suspicious Behavior Detection in CCTV*. IEEE IDICAIHEI.
* **Arquitectura:** YOLOv8 + MediaPipe + Dlib + SSIM.
* **Manejo espacial:** Imagen completa sin recorte adaptativo.
* **Métricas:** Estimaciones teóricas de exactitud 88.4%, latencia 55 ms, tasa de falsos positivos (FPR) 6.5%.

### 16. Jeoung et al. (2026)
* **Referencia:** Jeoung, J., Hong, T., Park, J., Jeong, K. (2026). *Automatic discovery of semantic ROIs for vision-based occupancy analysis in corridors*. Building and Environment, 298, 114656.
* **Arquitectura:** YOLO11m + BoT-SORT + Modelos Gaussianos Mixtos (GMM) + Diagramas de Voronoi.
* **Manejo espacial:** Descubrimiento automático de regiones de interés semánticas post-rastreo en pasillos.
* **Métricas:** MOTA 0.943, IDF1 0.919, exactitud de GMM 93.8–94.6%. Procesa cuadro completo antes de clusterizar.

### 17. Jiménez-Frías et al. (2026)
* **Referencia:** Jiménez-Frías, G.A., Hernandez-Lopez, F.J., Batard, T., Múñiz-Sánchez, V., Hayet, J.-B., Forti-Sosa, S., Pérez-Pech, E. (2026). *Improving the Automatic Counting in a Region of Interest in Videos of Urban Traffic Taken by Drones Using Video Stabilization*. Computación y Sistemas, 30(1).
* **Arquitectura:** Shi-Tomasi + RANSAC (estabilización) + YOLOv4 + IoU tracking.
* **Manejo espacial:** Línea virtual de cruce fija trazada manualmente sobre tomas aéreas 4K.
* **Métricas:** Detección de cercanía 75.38%, peatones 45.14%, velocidad 3.27 FPS debido al cálculo de estabilización y cuadro completo 4K.

### 18. Vu et al. (2026)
* **Referencia:** Vu, T.C., Nguyen, D.T., Dinh, L.Q., Nguyen, M.D., Setiadi, D.R.I.M., Nguyen, M.T. (2026). *Deep-Learning-Based Multi-Camera Framework for Indoor Human Detection and Presence Management*. Future Internet, 18(8), 435.
* **Arquitectura:** SCRFD (rostro) + ArcFace + YOLOv11n + DeepSORT.
* **Manejo espacial:** Polígonos virtuales fijos dibujados por el usuario; evaluados post-rastreo global.
* **Métricas:** mAP 0.66, 10.6 FPS. Alta sensibilidad a oclusiones parciales e iluminación; no alivia la carga de inferencia en la cámara.
