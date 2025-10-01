from flask import Flask
app = Flask(__name__)

@app.route('/')
def hola_mundo():
    mensaje = " "   

    '''
    <h1>Aaron Yepez Mendez 5 D programing</h1>
    '''
    return mensaje

@app.route('/suma/<v1>/<v2>')
def sumar(v1,v2):
    suma = str(float(v1) + float(v2))
    mensaje = f"<h1>La suma de {v1} + {v2} es {suma} </h1>"
    return mensaje

@app.route('/resta/<v1>/<v2>')
def restar(v1,v2):
    resta = str(float(v1) - float(v2))
    mensaje = f"<h1>La resta de {v1} - {v2} es {resta} </h1>"
    return mensaje

@app.route('/multiplicar/<v1>/<v2>')
def multiplicar(v1,v2):
    multiplicacion = str(float(v1) * float(v2))
    mensaje = f"<h1>La multiplicacion de {v1} * {v2} es {multiplicacion} </h1>"
    return mensaje

@app.route('/dividir/<v1>/<v2>')
def dividir(v1,v2):
    dividir = str(float(v1) / float(v2))
    mensaje = f"<h1>La division de {v1} / {v2} es {dividir} </h1>"
    return mensaje

@app.route('/minimo/<v1>/<v2>')
def minimo(v1,v2):
    if v1 < v2:
        return f"<h1> {v1} es menor que {v2} </h1>"
    else:
        return f"<h1> {v2} es menor que {v1} </h1>"

@app.route('/maximo/<v1>/<v2>')
def maximo(v1,v2):
    if v1 > v2:
        return f"<h1> {v1} es mayor que {v2} </h1>"
    else:
        return f"<h1> {v2} es mayor que {v1} </h1>"
    
if __name__ == '__main__':
    app.run(debug=True)