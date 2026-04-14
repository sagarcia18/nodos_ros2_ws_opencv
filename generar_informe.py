from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                 Table, TableStyle, HRFlowable, Preformatted)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

OUTPUT = '/home/santiago/ros2_ws/Informe_Practica2_Percepcion.pdf'

doc = SimpleDocTemplate(OUTPUT, pagesize=A4,
                        leftMargin=2.5*cm, rightMargin=2.5*cm,
                        topMargin=2.5*cm, bottomMargin=2.5*cm)

styles = getSampleStyleSheet()

# ---- estilos personalizados ----
titulo = ParagraphStyle('titulo', parent=styles['Title'],
                        fontSize=16, spaceAfter=6, alignment=TA_CENTER)
subtitulo = ParagraphStyle('subtitulo', parent=styles['Heading1'],
                           fontSize=13, textColor=colors.HexColor('#1a3c6e'),
                           spaceAfter=4, spaceBefore=12)
h2 = ParagraphStyle('h2', parent=styles['Heading2'],
                    fontSize=11, textColor=colors.HexColor('#2d6a9f'),
                    spaceAfter=3, spaceBefore=8)
body = ParagraphStyle('body', parent=styles['Normal'],
                      fontSize=10, leading=14, alignment=TA_JUSTIFY,
                      spaceAfter=4)
code_style = ParagraphStyle('code', parent=styles['Code'],
                            fontSize=8, leading=11, leftIndent=0,
                            backColor=colors.HexColor('#f4f4f4'),
                            borderColor=colors.HexColor('#cccccc'),
                            borderWidth=0.5, borderPadding=6,
                            fontName='Courier')
label = ParagraphStyle('label', parent=styles['Normal'],
                       fontSize=9, textColor=colors.HexColor('#555555'),
                       spaceAfter=2)

def code_block(text):
    return [Preformatted(text, code_style), Spacer(1, 0.3*cm)]

def section(title, level=1):
    s = subtitulo if level == 1 else h2
    return [Paragraph(title, s)]

def hr():
    return [HRFlowable(width='100%', thickness=0.5,
                       color=colors.HexColor('#cccccc'), spaceAfter=4)]

story = []

# ===== PORTADA =====
story.append(Spacer(1, 1*cm))
story.append(Paragraph('Institución Universitaria ITM', ParagraphStyle(
    'inst', parent=styles['Normal'], fontSize=11, alignment=TA_CENTER,
    textColor=colors.HexColor('#555555'))))
story.append(Paragraph('Curso: Robótica Móvil', ParagraphStyle(
    'curso', parent=styles['Normal'], fontSize=11, alignment=TA_CENTER,
    textColor=colors.HexColor('#555555'), spaceAfter=16)))
story.append(Paragraph('Práctica 2', ParagraphStyle(
    'p2', parent=styles['Normal'], fontSize=14, alignment=TA_CENTER,
    textColor=colors.HexColor('#1a3c6e'))))
story.append(Paragraph('Percepción Visual con ROS 2 y OpenCV', titulo))
story.append(Spacer(1, 0.4*cm))
story.append(Paragraph('Docente: Juan David Velásquez Bran', ParagraphStyle(
    'docente', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER,
    textColor=colors.HexColor('#555555'), spaceAfter=4)))
story.append(Paragraph('Fecha de entrega: 13 de abril de 2026', ParagraphStyle(
    'fecha', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER,
    textColor=colors.HexColor('#555555'))))
story.append(Spacer(1, 0.8*cm))
story += hr()
story.append(Spacer(1, 0.4*cm))

# ===== OBJETIVO =====
story += section('Objetivo General')
story.append(Paragraph(
    'Desarrollar competencias en percepción visual implementando nodos ROS 2 que '
    'procesan imágenes en tiempo real con OpenCV, comprendiendo el flujo '
    'publicador-suscriptor y aplicando técnicas básicas de visión por computadora.',
    body))
story.append(Spacer(1, 0.3*cm))

# ===== ARQUITECTURA =====
story += section('Arquitectura del sistema')
story.append(Paragraph(
    'Todos los nodos siguen el mismo patrón: se suscriben al tópico '
    '<b>/image_raw</b> (publicado por la cámara v4l2), procesan cada fotograma '
    'con OpenCV y publican el resultado como una nueva imagen.', body))
story.append(Spacer(1, 0.3*cm))

arch_data = [
    ['Componente', 'Tópico / Tipo', 'QoS'],
    ['v4l2_camera_node\n(publicador)', '/image_raw\nsensor_msgs/Image', 'BEST_EFFORT'],
    ['color_filter_node', '/color_filter/image\nsensor_msgs/Image', 'BEST_EFFORT (sub)\ndefault (pub)'],
    ['edge_detector_node', '/edge_detector/image\nsensor_msgs/Image', 'BEST_EFFORT (sub)'],
    ['motion_detector_node', '/motion_detector/image\nsensor_msgs/Image', 'BEST_EFFORT (sub)'],
    ['face_detector_node', '/face_detector/image\nsensor_msgs/Image', 'BEST_EFFORT (sub)'],
]
arch_table = Table(arch_data, colWidths=[4.5*cm, 6.5*cm, 5*cm])
arch_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a3c6e')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f0f5ff'), colors.white]),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#aaaaaa')),
    ('TOPPADDING', (0, 0), (-1, -1), 4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
]))
story.append(arch_table)
story.append(Spacer(1, 0.5*cm))

story.append(Paragraph(
    '<b>Nota sobre QoS:</b> La cámara publica con <i>BEST_EFFORT</i> (optimizado '
    'para velocidad, puede perder frames). Si el suscriptor usa <i>RELIABLE</i>, '
    'ROS 2 no establecerá la conexión porque los perfiles son incompatibles. '
    'Por eso todos los nodos usan BEST_EFFORT en la suscripción.', body))
story.append(Spacer(1, 0.5*cm))
story += hr()

# ===== NODO 1 =====
story += section('Nodo 1 — Filtro de Color (color_filter_node.py)')
story.append(Paragraph(
    '<b>Objetivo:</b> Segmentar objetos por color usando el espacio HSV '
    '(Hue-Saturation-Value). Por defecto detecta el color rojo y calcula '
    'el centroide del objeto detectado.', body))

story += section('Lógica de programación', 2)
story.append(Paragraph(
    '1. Convertir el frame de BGR a HSV con <code>cv2.cvtColor</code>.<br/>'
    '2. Crear una máscara binaria con <code>cv2.inRange</code> según los rangos H, S, V.<br/>'
    '3. Para el rojo se combinan dos rangos (0-10 y 170-180 en H) con OR.<br/>'
    '4. Aplicar la máscara al frame original con <code>cv2.bitwise_and</code>.<br/>'
    '5. Calcular el centroide con <code>cv2.moments</code> y dibujarlo.', body))

story += section('Variables y parámetros ROS 2', 2)
params_data = [
    ['Parámetro', 'Valor por defecto', 'Descripción'],
    ['h_min / h_max', '0 / 10', 'Rango de matiz (Hue)'],
    ['s_min / s_max', '120 / 255', 'Rango de saturación'],
    ['v_min / v_max', '70 / 255', 'Rango de valor (brillo)'],
]
t = Table(params_data, colWidths=[4*cm, 4.5*cm, 7.5*cm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2d6a9f')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#aaaaaa')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f0f5ff'), colors.white]),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
]))
story.append(t)
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph(
    'Los parámetros se pueden cambiar en tiempo de ejecución con:<br/>'
    '<code>ros2 param set /color_filter_node h_min 100</code>', body))

story += section('Fragmento clave del código', 2)
story += code_block(
"""# Convertir a HSV y crear máscara
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([h_min, s_min, v_min]),
                        np.array([h_max, s_max, v_max]))

# Reto 1: centroide con momentos de imagen
M = cv2.moments(mask)
if M['m00'] > 0:
    cx = int(M['m10'] / M['m00'])
    cy = int(M['m01'] / M['m00'])
    cv2.circle(result, (cx, cy), 8, (0, 255, 0), -1)"""
)

story += section('Resultados esperados', 2)
story.append(Paragraph(
    'La imagen publicada en <b>/color_filter/image</b> muestra solo los píxeles '
    'del color seleccionado. El punto verde indica el centroide del objeto. '
    'Con <code>rqt_image_view</code> se visualiza en tiempo real.', body))
story.append(Spacer(1, 0.4*cm))
story += hr()

# ===== NODO 2 =====
story += section('Nodo 2 — Detección de Bordes (edge_detector_node.py)')
story.append(Paragraph(
    '<b>Objetivo:</b> Detectar bordes en la imagen usando el algoritmo Canny '
    'y dibujar los contornos encontrados sobre el frame original.', body))

story += section('Lógica de programación', 2)
story.append(Paragraph(
    '1. Convertir el frame a escala de grises.<br/>'
    '2. Aplicar <code>cv2.GaussianBlur(gray, (5,5), 0)</code> para suavizar y reducir ruido.<br/>'
    '3. Detectar bordes con <code>cv2.Canny(blurred, t1, t2)</code>.<br/>'
    '4. Encontrar contornos con <code>cv2.findContours</code>.<br/>'
    '5. Dibujar los contornos sobre el frame original en verde.', body))

story += section('Parámetros ajustables', 2)
story.append(Paragraph(
    '• <b>threshold1</b> (por defecto 50): umbral inferior de Canny — píxeles con '
    'gradiente por debajo se descartan.<br/>'
    '• <b>threshold2</b> (por defecto 150): umbral superior — píxeles por encima '
    'se aceptan como bordes fuertes.<br/>'
    'Una relación 1:3 entre umbrales es un buen punto de partida.', body))

story += section('Fragmento clave del código', 2)
story += code_block(
"""blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blurred, threshold1, threshold2)

# Reto 2: encontrar y dibujar contornos
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL,
                                cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(result, contours, -1, (0, 255, 0), 1)"""
)

story += section('Por qué suavizar antes de Canny', 2)
story.append(Paragraph(
    'Canny calcula el gradiente de intensidad. El ruido de la cámara genera '
    'pequeñas variaciones de intensidad que Canny interpreta como bordes falsos. '
    'El blur gaussiano promedia los vecinos de cada píxel, eliminando estas '
    'variaciones antes de calcular el gradiente.', body))
story.append(Spacer(1, 0.4*cm))
story += hr()

# ===== NODO 3 =====
story += section('Nodo 3 — Detección de Movimiento (motion_detector_node.py)')
story.append(Paragraph(
    '<b>Objetivo:</b> Detectar movimiento comparando fotogramas consecutivos. '
    'Cuando hay movimiento, activa una alarma visual en pantalla.', body))

story += section('Lógica de programación', 2)
story.append(Paragraph(
    '1. Convertir el frame actual a gris y aplicar GaussianBlur(21,21) para ignorar '
    'variaciones de ruido pequeñas.<br/>'
    '2. Calcular la diferencia absoluta con el frame anterior: '
    '<code>cv2.absdiff(prev, gray)</code>.<br/>'
    '3. Binarizar con <code>cv2.threshold</code>: los píxeles que cambiaron más '
    'de <i>threshold</i> pasan a 255.<br/>'
    '4. Dilatar para unir regiones cercanas.<br/>'
    '5. Filtrar contornos pequeños por área (<i>min_area</i>).<br/>'
    '6. Dibujar rectángulo de alarma rojo y texto si se detectó movimiento.', body))

story += section('Variable de estado', 2)
story.append(Paragraph(
    '<code>self.prev_frame</code> almacena el fotograma anterior procesado. '
    'En el primer frame es <code>None</code>, por lo que no se procesa. '
    'Al final de cada callback se actualiza con el frame actual.', body))

story += section('Fragmento clave del código', 2)
story += code_block(
"""diff = cv2.absdiff(self.prev_frame, gray)
_, binary = cv2.threshold(diff, threshold, 255, cv2.THRESH_BINARY)
dilated = cv2.dilate(binary, None, iterations=2)

contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL,
                                cv2.CHAIN_APPROX_SIMPLE)
for cnt in contours:
    if cv2.contourArea(cnt) > min_area:
        motion_detected = True

# Reto 3: alarma visual
if motion_detected:
    cv2.rectangle(result, (0,0), (w, h), (0, 0, 255), 6)
    cv2.putText(result, 'MOVIMIENTO DETECTADO', (10, 45),
                cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)"""
)

story += section('Factores que afectan la detección', 2)
story.append(Paragraph(
    '• <b>Cambios de iluminación:</b> generan diferencias en todos los píxeles '
    'simultáneamente → falsos positivos. Solución: aumentar <i>threshold</i>.<br/>'
    '• <b>min_area</b>: filtra objetos pequeños como insectos o compresión de video.<br/>'
    '• El blur (21×21) reduce el efecto del ruido electrónico de la cámara.', body))
story.append(Spacer(1, 0.4*cm))
story += hr()

# ===== NODO 4 =====
story += section('Nodo 4 — Detección de Rostros (face_detector_node.py)')
story.append(Paragraph(
    '<b>Objetivo:</b> Detectar rostros y ojos usando clasificadores Haar Cascade '
    'de OpenCV. Es un método rápido basado en características de Haar.', body))

story += section('Lógica de programación', 2)
story.append(Paragraph(
    '1. Cargar el clasificador XML con <code>cv2.CascadeClassifier</code>. '
    'El nodo busca primero el archivo descargado en <i>haarcascades/</i>, '
    'y si no existe usa el que viene incluido con <i>opencv-python</i>.<br/>'
    '2. Convertir el frame a gris (los clasificadores Haar trabajan en gris).<br/>'
    '3. Ejecutar <code>detectMultiScale</code> que devuelve una lista de rectángulos.<br/>'
    '4. Para cada rostro detectado, buscar ojos dentro de su ROI.', body))

story += section('Parámetros de detectMultiScale', 2)
dm_data = [
    ['Parámetro', 'Valor', 'Efecto'],
    ['scaleFactor', '1.1', 'Escala de reducción en cada paso de la pirámide'],
    ['minNeighbors', '5', 'Detecciones mínimas para confirmar un rostro'],
    ['minSize', '(30, 30)', 'Tamaño mínimo de rostro en píxeles'],
]
t2 = Table(dm_data, colWidths=[4*cm, 3*cm, 9*cm])
t2.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2d6a9f')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#aaaaaa')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f0f5ff'), colors.white]),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
]))
story.append(t2)
story.append(Spacer(1, 0.3*cm))

story += section('Fragmento clave del código', 2)
story += code_block(
"""faces = self.face_cascade.detectMultiScale(
    gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

for (x, y, w, h) in faces:
    cv2.rectangle(result, (x, y), (x+w, y+h), (255, 0, 0), 2)

    # Reto 4: detectar ojos dentro del ROI del rostro
    roi_gray  = gray[y:y+h, x:x+w]
    roi_color = result[y:y+h, x:x+w]
    eyes = self.eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
    for (ex, ey, ew, eh) in eyes:
        cv2.rectangle(roi_color, (ex,ey), (ex+ew, ey+eh), (0,255,255), 1)"""
)

story += section('Descargar el clasificador (si no está presente)', 2)
story += code_block(
"""mkdir -p ~/ros2_ws/src/practica_percepcion/practica_percepcion/haarcascades
wget https://github.com/opencv/opencv/raw/master/data/haarcascades/\\
     haarcascade_frontalface_default.xml \\
     -O ~/ros2_ws/src/practica_percepcion/practica_percepcion/\\
        haarcascades/haarcascade_frontalface_default.xml"""
)
story.append(Paragraph(
    'Si no se descarga, el nodo usa automáticamente el clasificador incluido '
    'en el paquete <i>opencv-python</i> via <code>cv2.data.haarcascades</code>.', body))
story.append(Spacer(1, 0.4*cm))
story += hr()

# ===== COMPILACIÓN =====
story += section('Compilación y ejecución')
story += code_block(
"""# Compilar
cd ~/ros2_ws
colcon build --packages-select practica_percepcion
source install/setup.bash

# Terminal 1: cámara
ros2 run v4l2_camera v4l2_camera_node

# Terminal 2: nodo deseado (uno a la vez)
ros2 run practica_percepcion color_filter_node
ros2 run practica_percepcion edge_detector_node
ros2 run practica_percepcion motion_detector_node
ros2 run practica_percepcion face_detector_node

# Visualizar resultado
rqt_image_view   # seleccionar el tópico del nodo activo"""
)

story += section('Ajustar parámetros en tiempo de ejecución', 2)
story += code_block(
"""# Cambiar umbrales Canny sin reiniciar el nodo
ros2 param set /edge_detector_node threshold1 100
ros2 param set /edge_detector_node threshold2 200

# Cambiar color objetivo a azul (HSV: H ~ 100-130)
ros2 param set /color_filter_node h_min 100
ros2 param set /color_filter_node h_max 130
ros2 param set /color_filter_node s_min 80"""
)
story.append(Spacer(1, 0.3*cm))
story += hr()

# ===== RETOS =====
story += section('Resumen de retos implementados')
retos_data = [
    ['#', 'Nodo', 'Reto', 'Función OpenCV'],
    ['1', 'color_filter_node', 'Centroide del objeto detectado', 'cv2.moments(mask)'],
    ['2', 'edge_detector_node', 'Dibujar contornos detectados', 'cv2.findContours + cv2.drawContours'],
    ['3', 'motion_detector_node', 'Alarma visual de movimiento', 'cv2.rectangle + cv2.putText'],
    ['4', 'face_detector_node', 'Detección de ojos en el ROI del rostro', 'detectMultiScale sobre ROI'],
]
t3 = Table(retos_data, colWidths=[0.8*cm, 4.5*cm, 5.5*cm, 5.2*cm])
t3.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a3c6e')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#aaaaaa')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f0f5ff'), colors.white]),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
]))
story.append(t3)
story.append(Spacer(1, 0.5*cm))
story += hr()

# ===== CONCLUSIONES =====
story += section('Análisis y conclusiones')
story.append(Paragraph('<b>¿Por qué HSV y no BGR para filtrar color?</b>', body))
story.append(Paragraph(
    'En BGR, el color rojo cambia mucho al variar la iluminación porque los tres '
    'canales se mezclan. HSV separa el matiz (H) del brillo (V), por lo que el '
    'mismo color rojo bajo distintas iluminaciones mantiene H similar pero varía V. '
    'Basta ajustar el rango de V para ser robusto a cambios de luz.', body))

story.append(Paragraph('<b>¿Por qué el suavizado mejora la detección de bordes?</b>', body))
story.append(Paragraph(
    'Canny calcula gradientes de intensidad. El ruido electrónico de la cámara '
    'crea variaciones aleatorias de 1-3 píxeles que el algoritmo interpreta como '
    'bordes. El blur promedia esas variaciones, dejando solo los cambios reales '
    '(bordes de objetos).', body))

story.append(Paragraph('<b>Limitaciones de Haar Cascade vs. métodos modernos</b>', body))
story.append(Paragraph(
    'Haar Cascade es rápido y funciona sin GPU, pero su precisión cae con '
    'rotaciones de cabeza mayores a ~30° y con iluminación lateral fuerte. '
    'Métodos como MediaPipe FaceMesh o MTCNN usan redes neuronales y son '
    'más robustos aunque requieren más recursos computacionales.', body))

story.append(Spacer(1, 0.5*cm))
story.append(Paragraph(
    'Informe generado automáticamente — Práctica 2, Robótica Móvil, ITM — 2026',
    ParagraphStyle('pie', parent=styles['Normal'], fontSize=8,
                   textColor=colors.HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print(f'PDF generado: {OUTPUT}')
