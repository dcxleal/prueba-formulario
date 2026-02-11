from flask import Flask, render_template, request, redirect, url_for, send_from_directory, make_response
import pymysql
import os
import base64
import io
from fpdf import FPDF
from PIL import Image

app = Flask(__name__)

# Configuración de conexión manual (más estable para Windows)
def obtener_conexion():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='admin08/', # Tu clave de la imagen
        db='app_prueba'
    )

app.config['UPLOAD_FOLDER'] = 'pdf'
import base64

@app.template_filter('b64encode')
def b64encode_filter(s):
    if s:
        return base64.b64encode(s).decode('utf-8')
    return ""

@app.route('/')
def index():
    db = obtener_conexion()
    cur = db.cursor()
    # Traemos todo (*) para asegurar que no falte nada
    cur.execute("SELECT * FROM trabajos")
    datos = cur.fetchall()
    db.close()
    return render_template('index.html', trabajos=datos)
@app.route('/ver_pdf/<filename>')
def ver_pdf(filename):
    # Esto busca en la carpeta 'pdf' que tienes en la raíz de tu proyecto
    return send_from_directory('pdf', filename)
@app.route('/guardar', methods=['POST'])
def guardar():
    if request.method == 'POST':
        # (Aquí va el mismo código de captura de datos que ya tenías)
        titulo = request.form['titulo']
        tipo = request.form['tipo']
        autor = request.form['autor']
        univ = request.form['universidad']
        claves = request.form['palabras_claves']
        resumen = request.form['resumen']
        curso = request.form['curso']
        ciudad = request.form['ciudad']
        especialidad = request.form['especialidad']

        foto = request.files['imagen'].read()
        pdf = request.files['pdf']
        ruta_pdf = os.path.join(app.config['UPLOAD_FOLDER'], pdf.filename)
        pdf.save(ruta_pdf)

        # Insertar usando la nueva conexión
        db = obtener_conexion()
        cur = db.cursor()
        sql = """INSERT INTO trabajos (titulo_trabajo, tipo_trabajo, autor, universidad, 
                 palabras_claves, resumen, curso, imagen, pdf_ruta, ciudad, especialidad) 
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        cur.execute(sql, (titulo, tipo, autor, univ, claves, resumen, curso, foto, ruta_pdf, ciudad, especialidad))
        db.commit()
        db.close()
        
        return redirect(url_for('index'))
    
@app.route('/generar_pdf/<int:id>')
def generar_pdf(id):
    db = obtener_conexion()
    cur = db.cursor()
    # Traemos todos los campos del registro
    cur.execute("SELECT * FROM trabajos WHERE id = %s", (id,))
    t = cur.fetchone()
    db.close()

    if not t:
        return "Trabajo no encontrado", 404

    # Configuración del documento
    pdf = FPDF()
    pdf.add_page()
    
    # Encabezado
    pdf.set_font("Arial", 'B', 18)
    pdf.set_text_color(0, 123, 255) # Azul como tu formulario
    pdf.cell(190, 15, "REPORTE DETALLADO DE TRABAJO", ln=True, align='C')
    pdf.ln(5)
    
    # Línea decorativa
    pdf.set_draw_color(0, 123, 255)
    pdf.line(10, 32, 200, 32)
    pdf.ln(10)

    # Cuerpo del reporte
    pdf.set_text_color(0, 0, 0) # Volver a negro
    pdf.set_font("Arial", 'B', 12)
    
    #  escribir filas de datos
    def escribir_dato(etiqueta, valor):
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(40, 8, f"{etiqueta}:", ln=False)
        pdf.set_font("Arial", '', 12)
        pdf.cell(150, 8, f"{valor}", ln=True)

    # Mapeo de datos según tus índices de DB
    escribir_dato("Título", t[1])
    escribir_dato("Tipo", t[2])
    escribir_dato("Autor", t[3])
    escribir_dato("Universidad", t[4])
    escribir_dato("Ciudad", t[10])
    escribir_dato("Curso", t[7])
    escribir_dato("Especialidad", t[11])
    
    pdf.ln(5)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(190, 8, "Resumen:", ln=True)
    pdf.set_font("Arial", '', 11)
    # multi_cell permite que el resumen largo baje de línea automáticamente
    pdf.multi_cell(0, 6, str(t[6])) 
    
    # Imagen Adjunta
    if t[8]:
        try:
            img_binaria = io.BytesIO(t[8])
            img = Image.open(img_binaria).convert('RGB')
            ruta_temp = "temp_reporte.jpg"
            img.save(ruta_temp, "JPEG")
            
            pdf.ln(10)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(190, 8, "Imagen del Proyecto:", ln=True)
            pdf.image(ruta_temp, x=10, w=110) # Ajuste de tamaño
        except Exception as e:
            pdf.set_text_color(255, 0, 0)
            pdf.cell(190, 8, f"(Error al cargar imagen: {str(e)})", ln=True)

    # respuesta del navegador
    response = make_response(pdf.output(dest='S').encode('latin-1'))
    response.headers.set('Content-Type', 'application/pdf')
    response.headers.set('Content-Disposition', 'inline', filename=f'reporte_{t[1]}.pdf')
    return response

if __name__ == '__main__':
    app.run(debug=True)