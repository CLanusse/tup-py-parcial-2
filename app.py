from flask import Flask
from rutas.rutas_libros import bp_libros
from rutas.rutas_hijos import bp_hijos

app = Flask(__name__)

app.register_blueprint(bp_libros)
app.register_blueprint(bp_hijos)

if __name__ == '__main__':
    app.run(debug=True)