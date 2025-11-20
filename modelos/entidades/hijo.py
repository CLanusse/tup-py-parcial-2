from modelos.entidades.libro import Libro
from modelos.entidades.libroDigital import LibroDigital
from modelos.entidades.libroFisico import LibroFisico

class Hijo():
    @classmethod
    def fromDiccionario(cls, diccionario: dict):
        if not isinstance(diccionario, dict):
            raise Exception('El parámetro recibido debe ser de tipo dict')
        if not 'dni' in diccionario or not 'nombre' in diccionario or not 'apellido' in diccionario or not 'nombrePadre' in diccionario or not 'libroPreferido' in diccionario:
            raise Exception('Faltan claves en el dict.') 
        
        libroPreferido = (LibroDigital.fromDiccionario(diccionario['libroPreferido']) 
                          if 'formato' in diccionario['libroPreferido'] 
                          else LibroFisico.fromDiccionario(diccionario['libroPreferido']))
                          
        return cls(
            diccionario['dni'],
            diccionario['nombre'],
            diccionario['apellido'],
            diccionario['nombrePadre'],
            libroPreferido
        )
    
    def __init__(self, dni: int, nombre: str, apellido: str, nombrePadre: str, libroPreferido: Libro):
        if not isinstance(dni, int) or dni < 0:
            raise ValueError('El dni debe ser un entero positivo')
        if not isinstance(nombre, str) or nombre == "" or nombre.isspace():
            raise ValueError('El título no puede estar vacío')
        if not isinstance(apellido, str) or apellido == "" or apellido.isspace():
            raise ValueError('El apellido no puede estar vacío')
        if not isinstance(nombrePadre, str) or nombrePadre == "" or nombrePadre.isspace():
            raise ValueError('La nombre del padre no puede estar vacío')
        if not isinstance(libroPreferido, Libro):
            raise ValueError('El libro preferido debe ser de tipo Libro')
        self.__dni = dni
        self.__nombre = nombre
        self.__apellido = apellido
        self.__nombrePadre = nombrePadre
        self.__libroPreferido = libroPreferido

    def obtenerDni(self):
        return self.__dni
    
    def obtenerNombre(self):
        return self.__nombre
    
    def obtenerApellido(self):
        return self.__apellido
    
    def obtenerNombrePadre(self):
        return self.__nombrePadre
    
    def obtenerLibroPreferido(self):
        return self.__libroPreferido
    
    def establecerNombre(self, nombre: str):
        if not isinstance(nombre, str) or nombre == "" or nombre.isspace():
            raise ValueError('El título no puede estar vacío')
        self.__nombre = nombre

    def establecerApellido(self, apellido: str):
        if not isinstance(apellido, str) or apellido == "" or apellido.isspace():
            raise ValueError('El apellido no puede estar vacío')
        self.__apellido = apellido

    def establecerNombrePadre(self, nombrePadre: str):
        if not isinstance(nombrePadre, str) or nombrePadre == "" or nombrePadre.isspace():
            raise ValueError('El nombre del padre no puede estar vacío')
        self.__nombrePadre = nombrePadre

    def establecerLibroPreferido(self, libroPreferido: Libro):
        if not isinstance(libroPreferido, Libro):
            raise ValueError('El libro preferido debe ser de tipo Libro')
        self.__libroPreferido = libroPreferido

    def toDiccionario(self):
        return {
            'dni': self.obtenerDni(),
            'nombre': self.obtenerNombre(),
            'apellido': self.obtenerApellido(),
            'nombrePadre': self.obtenerNombrePadre(),
            'libroPreferido': self.obtenerLibroPreferido().toDiccionario()
        }