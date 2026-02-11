# prueba-formulario
Se encuentra el formulario solicitado en python conectado a Mysql para la prueba de la SCCOT
# 📚 Sistema de Gestión de Trabajos Académicos

Este proyecto es una aplicación web desarrollada con **Flask** que permite el registro, almacenamiento y gestión de trabajos universitarios. Incluye la funcionalidad de generar reportes automáticos en PDF con imágenes procesadas desde la base de datos.

## 🚀 Funcionalidades
* **Registro de Trabajos**: Formulario completo para capturar título, autor, universidad, ciudad, curso y especialidad.
* **Gestión de Archivos**: Soporte para carga de imágenes (LONGBLOB en MySQL) y documentos PDF.
* **Reportes Dinámicos**: Generación de un reporte PDF detallado que incluye toda la información del registro y la imagen adjunta.
* **Interfaz Armónica**: Tabla de visualización con estilos consistentes y botones de acción rápidos.

## 🛠️ Tecnologías Utilizadas
* **Backend**: Python 3 + Flask.
* **Base de Datos**: MySQL (PyMySQL).
* **Librerías de PDF**: FPDF.
* **Procesamiento de Imagen**: Pillow (PIL) para garantizar compatibilidad de formatos en los reportes.

## 📦 Instalación
1. Clona el repositorio.
2. Instala las dependencias: `pip install -r requirements.txt`.
3. Configura tu base de datos en `app.py`.
4. Ejecuta la aplicación: `python app.py`.
