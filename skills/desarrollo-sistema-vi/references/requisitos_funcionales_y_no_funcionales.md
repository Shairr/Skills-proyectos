# Especificación de Requisitos, Historias de Usuario y Casos de Prueba (Capítulos 8 al 10 de `Requisitos_Sistema_VI`)

Documento de referencia oficial destilado de **`Requisitos_Sistema_VI`** (Versión V 1.2, Fecha: 26/11/2026, Autores: Farid Hinojoza y Denilson Celi, Google Drive ID: `1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`).

---

## 1. Requisitos Funcionales (`RF-01` a `RF-17` - Tabla 13)

| Código | Módulo | Descripción del Requisito Funcional | Prioridad |
| :---: | :--- | :--- | :---: |
| **RF-01** | Autenticación | El sistema validará las credenciales del usuario registrado estableciendo una sesión única no recurrente a nivel de cuenta. | Alta |
| **RF-02** | Autenticación | El sistema permitirá recuperar y actualizar la contraseña en dos pasos enviando un código temporal al correo registrado. | Media |
| **RF-03** | Monitoreo en Vivo | El sistema se conectará al flujo de una cámara en tiempo real y permitirá iniciar o detener la vigilancia. | Alta |
| **RF-04** | Cerco Virtual | El sistema exigirá que el usuario defina un nuevo cerco en cada interacción sin almacenar cercos preconfigurados en BD. | Alta |
| **RF-05** | Cerco Virtual | El sistema permitirá cerrar el polígono del cerco únicamente cuando tenga entre cuatro como mínimo y seis vértices como máximo. | Alta |
| **RF-06** | Cerco Virtual | El sistema permitirá arrastrar en vivo los vértices del cerco con el ratón para reajustar la zona o limpiar el lienzo. | Alta |
| **RF-07** | Detección IA | El sistema aislará el área del cerco y ejecutará el modelo YOLO sobre CPU y RAM para detectar personas en la zona. | Alta |
| **RF-08** | Seguimiento | El sistema asignará un identificador único a cada persona detectada y trazará su trayectoria mediante ByteTrack. | Alta |
| **RF-09** | Merodeo | El sistema verificará qué personas están dentro del cerco, medirá su tiempo de estancia y evaluará si su ruta es recurrente. | Alta |
| **RF-10** | Merodeo | El sistema permitirá ajustar en vivo los deslizadores de umbrales de tiempo y recorrido sin detener ni reiniciar el video. | Alta |
| **RF-11** | Métricas | El sistema mostrará en ambos modos las ocho métricas computacionales (`FPS`, inferencia en `ms`, `% de área`, `% de CPU`, `MB de RAM`, `% de GPU`, ancho de banda en `KB/s` y `alertas`) y, exclusivamente en el modo evaluación a partir del *Ground Truth* del dataset público, las cuatro métricas de efectividad operativa (`Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`). | Alta |
| **RF-12** | Alertas | El sistema cambiará el color del cerco en vivo entre verde, amarillo y rojo según el estado de alerta de la zona. | Alta |
| **RF-13** | Alertas | El sistema capturará automáticamente una fotografía en formato `.jpg` y guardará la alerta vinculada al usuario autenticado en la base de datos al confirmarse. | Alta |
| **RF-14** | Alertas | El sistema abrirá una ventana emergente con la fotografía `.jpg` ampliada y sus datos al pulsar el botón de ver captura. | Media |
| **RF-15** | Modo Evaluación | El sistema permitirá subir un video `.mp4` de un dataset público, definir el cerco de 4 a 6 vértices, comparar ambos modos registrando los datos del *Ground Truth* con cada alerta y evaluación asociados al usuario en MongoDB y extraerlos en formato `.json` para el cálculo automatizado de `Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`. | Alta |
| **RF-16** | Reportes | El sistema permitirá filtrar el historial de alertas del usuario autenticado y descargar sus registros y datos de evaluación/*Ground Truth* de MongoDB en formato `.csv` y `.json` (con `.json` exclusivo para el cálculo automatizado de las cuatro métricas de efectividad operativa). | Media |
| **RF-17** | Autenticación | El sistema permitirá el registro directo de nuevos usuarios sin roles jerárquicos, validando unicidad de usuario y correo electrónico, coincidencia de contraseñas y encriptación con Bcrypt. | Alta |

---

## 2. Requisitos No Funcionales (`RNF-01` a `RNF-08` - Tabla 14)

| Código | Categoría | Descripción del Requisito No Funcional |
| :---: | :--- | :--- |
| **RNF-01** | Ejecución CPU y RAM | El backend ejecutará todo el pipeline de visión artificial sobre procesador CPU y memoria RAM sin requerir GPU dedicada *(Anotación técnica: la integración operativa de la métrica `% de GPU` frente a la ejecución exclusiva en CPU/RAM queda registrada como nota a considerar para definición en fases posteriores; en CPU reporta `0.0 %`)*. |
| **RNF-02** | Integridad de Recorte | El recorte del área enviada al detector conservará completa la figura de las personas para no afectar su detección. |
| **RNF-03** | Sesión Única | El sistema admitirá únicamente sesiones únicas no recurrentes a nivel de cada usuario registrado, sin jerarquías de roles ni personalización de perfiles. |
| **RNF-04** | Cercos por Sesión | Los cercos virtuales existirán únicamente en la memoria de la sesión actual sin guardarse como preconfigurados en BD. |
| **RNF-05** | Rango de Vértices | El lienzo interactivo bloqueará el cierre de cercos con menos de cuatro puntos e impedirá marcar más de seis vértices. |
| **RNF-06** | Compatibilidad | El cargador de la modalidad de evaluación rechazará cualquier archivo que no tenga extensión de video `.mp4`. |
| **RNF-07** | Almacenamiento | La base de datos MongoDB local en Docker Compose guardará automáticamente documentos JSON y capturas `.jpg` sin almacenar videos completos. |
| **RNF-08** | Accesibilidad Web | La aplicación estará empaquetada en Docker Compose y desplegada en el servidor del campus universitario para ser accesible desde cualquier navegador web. |

---

## 3. Épicas e Historias de Usuario (`EP-01` a `EP-04` y `US-01` a `US-11` - Tablas 15 y 16)

### Épicas del Proyecto (Tabla 15)
* **EP-01 (Sesión Única, Cámara en Vivo y Cerco de 4 a 6 Vértices):** Gestionar el acceso de usuarios sin roles con sesión única por cuenta, la cámara en vivo y el trazado en cada sesión de un cerco de entre 4 y 6 vértices.
* **EP-02 (Detección IA, Seguimiento y Telemetría CPU y RAM):** Aislar el área del cerco para detectar personas con YOLO y ByteTrack en CPU y RAM midiendo las 8 métricas computacionales (incluyendo `% de GPU` y ancho de banda en `KB/s`), e incorporar el registro directo de nuevos usuarios.
* **EP-03 (Reglas de Merodeo, Alertas y Capturas Automáticas):** Evaluar tiempo y trayectoria recurrente, cambiar el color del cerco y guardar alertas y capturas `.jpg` automáticamente.
* **EP-04 (Modo Evaluación .MP4, Reportes y Despliegue):** Comparar las 8 métricas computacionales con y sin cerco mediante videos `.mp4` de un dataset público, registrar el *Ground Truth* en MongoDB y extraer los datos en formato `.json` para calcular las 4 métricas de efectividad (`Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`), además de desplegar el aplicativo con Docker Compose en el servidor del campus universitario.

### Catálogo de Historias de Usuario y Criterios de Aceptación (Tabla 16)

| Código | Épica | Historia de Usuario | Criterio de Aceptación Verificable |
| :---: | :---: | :--- | :--- |
| **US-01** | EP-01 | Como usuario registrado, quiero iniciar una sesión única no recurrente y poder recuperar mi contraseña para acceder al sistema. | El sistema valida las credenciales con Bcrypt, establece una única sesión activa a nivel de usuario con JWT y permite restablecer la clave por correo. |
| **US-02** | EP-01 | Como usuario, quiero conectar una cámara en tiempo real con controles de inicio y detención para vigilar la escena. | El lienzo web transmite el flujo continuo de la cámara conectada sin incluir subida de archivos ni barras de retroceso. |
| **US-03** | EP-01 | Como usuario, quiero definir en cada interacción un cerco de mínimo cuatro y máximo seis vértices para delimitar el área. | El lienzo exige entre 4 y 6 puntos para cerrar el cerco, permite mover sus esquinas en vivo y no almacena cercos preconfigurados. |
| **US-04** | EP-02 | Como sistema, quiero ejecutar YOLO sobre el área del cerco utilizando CPU y memoria RAM para optimizar el procesamiento. | La detección identifica exclusivamente personas dentro de la región delimitada operando en CPU y RAM sin requerir GPU. |
| **US-05** | EP-02 | Como usuario, quiero que cada persona conserve su ruta con ByteTrack y ver en vivo las métricas computacionales de FPS, ms, % de área, % de CPU, MB de RAM, % de GPU, ancho de banda en KB/s y alertas. | El lienzo muestra los identificadores y trayectorias junto con las 8 métricas computacionales: `FPS`, `ms` de inferencia, `% de área`, `% de CPU`, `MB de RAM`, `% de GPU`, ancho de banda en `KB/s` y conteo de peatones y alertas. |
| **US-06** | EP-03 | Como sistema, quiero medir el tiempo de estancia y el recorrido de cada persona en el cerco para detectar merodeo. | El motor calcula los segundos dentro del polígono e identifica trayectorias recurrentes según los umbrales activos en la sesión. |
| **US-07** | EP-03 | Como usuario, quiero ajustar los deslizadores de umbrales en vivo y ver el cambio de color del cerco ante una alerta. | Al aplicar los umbrales se actualizan en la sesión sin reiniciar el video y el cerco cambia entre verde, amarillo y rojo. |
| **US-08** | EP-03 | Como usuario, quiero que las alertas y sus fotos `.jpg` se guarden automáticamente y poder ver la imagen ampliada. | Al confirmarse la alerta se guarda en MongoDB local vinculada al usuario autenticado con su captura `.jpg` y el botón abre la ventana emergente con la foto. |
| **US-09** | EP-04 | Como evaluador, quiero subir un video `.mp4` de un dataset público y trazar de 4 a 6 vértices para comparar las 8 métricas computacionales y obtener en `.json` las 4 métricas de efectividad frente a escena completa. | El sistema valida el `.mp4`, exige definir el cerco en esa interacción, compara `FPS`, `ms`, `% de área`, `% de CPU`, `MB de RAM`, `% de GPU`, ancho de banda en `KB/s` y alertas, registra el *Ground Truth* en MongoDB asociado al usuario y extrae los datos en formato `.json` para el cálculo automatizado de `Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`. |
| **US-10** | EP-04 | Como usuario, quiero filtrar el historial de alertas, descargar reportes en `.csv` o `.json` y acceder al sistema desde la web. | La vista de historial filtra los eventos propios del usuario autenticado, descarga los archivos correctamente y la aplicación opera desplegada en el servidor del campus universitario. |
| **US-11** | EP-02 | Como nuevo usuario, quiero registrarme directamente en el sistema con usuario, correo y contraseña para crear mi propia cuenta. | El formulario valida los cuatro campos obligatorios y coincidencia de contraseñas, rechaza usuario o correo duplicado, guarda el hash Bcrypt en MongoDB sin jerarquías de roles y redirige al inicio de sesión. |

---

## 4. Matriz de Trazabilidad y Casos de Prueba de Aceptación (`CP-01` a `CP-09` - Tablas 17 y 18)

| Caso de Prueba | Requisitos | Historias | Pantalla o Ruta | Escenario de Prueba | Resultado Esperado |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **CP-01** | RF-01, RF-02 | US-01 | Pantallas de Inicio de Sesión y Recuperación (`/api/auth/login`, `/api/auth/recuperar`) | Inicio de sesión con cuenta registrada, validación de sesión única por usuario no recurrente y recuperación de clave. | El usuario ingresa bajo sesión única activa a nivel de cuenta con JWT, sin sesiones simultáneas ni recurrentes, y puede restablecer su clave por correo. |
| **CP-02** | RF-03 | US-02 | Vista Monitoreo en Vivo y canal `/ws/monitoreo` | Conexión de una cámara en tiempo real y accionamiento de los botones de iniciar y detener vigilancia. | El lienzo reproduce el flujo de la cámara conectada en vivo sin bloqueos y detiene la transmisión al pulsar el botón. |
| **CP-03** | RF-04, RF-05, RF-06 | US-03 | Lienzo HTML5 Canvas (Cerco de 4 a 6 vértices en sesión) | Definición del cerco en la interacción actual probando con 3 puntos, luego entre 4 y 6 puntos, e intentando un séptimo. | El sistema exige definir el cerco en cada sesión, bloquea menos de 4 puntos, acepta de 4 a 6 y no permite más de 6. |
| **CP-04** | RF-07, RF-08, RF-11 | US-04, US-05 | Motor YOLO, ByteTrack y monitor de 8 métricas computacionales (`CPU`, `RAM`, `% GPU` y `KB/s`) | Ejecución de detección y seguimiento en el cerco verificando las 8 métricas computacionales en pantalla. | YOLO y ByteTrack operan mostrando en pantalla las 8 métricas computacionales: `FPS`, `ms`, `% de área`, `% de CPU`, `MB de RAM`, `% de GPU`, ancho de banda en `KB/s` y conteo de peatones y alertas. |
| **CP-05** | RF-09, RF-10, RF-12 | US-06, US-07 | Motor de merodeo, deslizadores y estado del cerco | Permanencia prolongada o recorrido repetitivo de un peatón dentro del cerco y ajuste de umbrales en vivo. | El cerco cambia de verde a amarillo y luego a rojo al superar el umbral actualizado sin reiniciar el video. |
| **CP-06** | RF-13, RF-14 | US-08 | Guardado automático de alerta y visor modal `.jpg` | Confirmación de una alerta roja y clic sobre el botón de ver captura fotográfica ampliada. | El evento y su foto `.jpg` se guardan automáticamente en MongoDB local y se abre la ventana emergente con la imagen. |
| **CP-07** | RF-15 | US-09 | Vista Modo Evaluación y ruta `/api/evaluacion/mp4` | Subida de archivo `.mp4` de un dataset público en evaluación, definición del cerco de 4 a 6 vértices, ejecución de la comparativa dual con registro de *Ground Truth* y extracción en `.json`. | El sistema valida el `.mp4`, compara las 8 métricas computacionales (`FPS`, `ms`, `% de área`, `% de CPU`, `MB de RAM`, `% de GPU`, `KB/s` y alertas) en ambos modos, guarda el *Ground Truth* junto con las alertas y evaluaciones en MongoDB local y extrae el archivo `.json` para el cálculo automatizado de `Precisión`, `Sensibilidad`, `Puntaje F1` y `Exactitud`. |
| **CP-08** | RF-16 | US-10 | Vista Historial y ruta `/api/reportes/exportar` | Filtrado de eventos en la vista de historial y descarga de reportes en formatos `.csv` y `.json`. | La tabla filtra las alertas por motivo, muestra la captura en el visor y descarga los archivos `.csv` y `.json`. |
| **CP-09** | RF-17 | US-11 | Pantalla de Registro de Usuario (`/api/auth/registro`) | Registro directo de nuevo usuario probando datos válidos, contraseñas distintas y usuario o correo ya existente. | El sistema crea la cuenta en MongoDB con Bcrypt ante datos válidos y únicos, muestra error descriptivo ante duplicados o claves distintas y permite iniciar sesión luego. |
