from flask import Blueprint, jsonify, request
from modelos.entidades.hijo import Hijo
from modelos.repositorios.repositorios import obtenerRepoHijos

repo_hijos = obtenerRepoHijos()

bp_hijos = Blueprint('bp_hijos', __name__)


@bp_hijos.route('/hijos', methods=['GET'])
def obtener_hijos():
    hijos = repo_hijos.obtenerHijos()
    lista_hijos = []
    for hijo in hijos:
        lista_hijos.append(hijo.toDiccionario())
    return jsonify(lista_hijos), 200


@bp_hijos.route('/hijos/<int:dni>', methods=['GET'])
def obtener_hijo(dni):
    hijo = repo_hijos.obtenerHijoPorDni(dni)
    if hijo == None:
        return jsonify({'mensaje': 'Hijo no encontrado'}), 404
    return jsonify(hijo.toDiccionario()), 200


@bp_hijos.route('/hijos', methods=['POST'])
def agregar_hijo():
    if request.is_json:
        datos = request.json
        if (
            "dni" in datos
            and "nombre" in datos
            and "apellido" in datos
            and "nombrePadre" in datos
            and "libroPreferido" in datos
        ):
            try:
                if repo_hijos.existeHijo(datos['dni']):
                    return jsonify({'mensaje': 'El hijo ya existe'}), 400
                
                nuevo_hijo = Hijo.fromDiccionario(datos)
                if repo_hijos.agregarHijo(nuevo_hijo):
                    return jsonify({'mensaje': 'El hijo fue creado con éxito', 'hijo': nuevo_hijo.toDiccionario()}), 201
            except Exception as e:
                return jsonify({'mensaje': str(e)}), 400
        else:
            return jsonify({"error": "Datos incompletos en la petición (dni, nombre, apellido, nombrePadre, libroPreferido)"}), 400
    else:
        return jsonify({'mensaje': 'El formato de los datos debe ser JSON'}), 400
    

@bp_hijos.route('/hijos/<int:dni>', methods=['PUT'])
def actualizar_hijo(dni):
    if request.is_json:
        datos = request.json
        datos['dni'] = dni
        if (
            "nombre" in datos
            and "apellido" in datos
            and "nombrePadre" in datos
            and "libroPreferido" in datos
        ):
            try:
                if not repo_hijos.existeHijo(dni):
                    return jsonify({'mensaje': 'Hijo no encontrado'}), 404
                
                hijo_actualizado = Hijo.fromDiccionario(datos)
                if repo_hijos.modificarHijo(dni, hijo_actualizado):
                    return jsonify({'mensaje': 'El hijo fue actualizado con éxito', 'hijo': hijo_actualizado.toDiccionario()}), 200
            except Exception as e:
                return jsonify({'mensaje': str(e)}), 400
        else:
            return jsonify({"error": "Datos incompletos en la petición (nombre, apellido, nombrePadre, libroPreferido)"}), 400
    else:
        return jsonify({'mensaje': 'El formato de los datos debe ser JSON'}), 400

@bp_hijos.route('/hijos/<int:dni>', methods=['DELETE'])
def eliminar_hijo(dni):
    if repo_hijos.eliminarHijo(dni):
        return jsonify({'mensaje': 'Hijo eliminado'}), 200
    return jsonify({'mensaje': 'Hijo no encontrado'}), 404