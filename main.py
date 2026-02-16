from flask import Flask, render_template, request, send_file
import tempfile
import os

app = Flask(__name__)

def result_calculate(size: int, lights: int, devices: int) -> float:
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5
    return size * home_coef + lights * light_coef + devices * devices_coef

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/size/<int:size>')
def select_lights(size):
    return render_template('lights.html', size=size)

@app.route('/size/<int:size>/lights/<int:lights>')
def select_devices(size, lights):
    return render_template('electronics.html', size=size, lights=lights)

@app.route('/size/<int:size>/lights/<int:lights>/devices/<int:devices>')
def show_result(size, lights, devices):
    result = result_calculate(size, lights, devices)
    return render_template('end.html', result=result)

# 🆕 NUEVA RUTA: mostrar formulario
@app.route('/form')
def form():
    return render_template('form.html')

# 🆕 NUEVA RUTA: procesar formulario
@app.route('/form/submit', methods=['POST'])
def submit_form():
    # Declarar variables para la recogida de datos
    name = request.form['name']  # Ejemplo: así se obtiene el nombre del formulario
    email = request.form['email']
    address = request.form['address']
    date = request.form['date']
    with open('form.txt', 'a', encoding='utf-8') as f:
        f.write(f"Nombre: {name}\nEmail: {email}\nDireccion: {address}\nFecha : {date}\n\n")

    # Puedes guardar tus datos o enviarlos por correo electrónico

    return render_template('form_result.html',
                           # Coloca aquí las variables que obtuviste del formulario
                           name=name,
                           email=email,
                           address=address,
                           date=date
                           )

@app.route('/download/<path:filename>')
def download_file(filename):
    # Seguridad: solo permite descargar archivos temporales
    if os.path.exists(filename):
        return send_file(filename, as_attachment=True, download_name='formulario.txt', mimetype='text/plain')
    else:
        return "Archivo no encontrado", 404

if __name__ == '__main__':
    app.run(debug=True)