from modelos.entidades.hijo import Hijo
import json

class RepositorioHijos:
    __ruta_archivo = "datos/hijos.json"

    def __init__(self):
        self.__hijos: list[Hijo] = []
        self.__cargarHijos()

    def __cargarHijos(self):
        try:
            with open(RepositorioHijos.__ruta_archivo, 'r') as archivo:
                diccionario = json.load(archivo)
                for hijo in diccionario:
                    self.__hijos.append(Hijo.fromDiccionario(hijo))
        except FileNotFoundError:
            print("No se encontró el archivo de hijos")
        except Exception as e:
            print("Error cargando los hijos del archivo.\n" + str(e))

    def __guardarHijos(self):
        try:
            with open(RepositorioHijos.__ruta_archivo, 'w') as archivo:
                lista_dicc = []
                for hijo in self.__hijos:
                    lista_dicc.append(hijo.toDiccionario())
                json.dump(lista_dicc, archivo, indent=4)
        except Exception as e:
            print("Error guardando los hijos en el archivo.\n" + str(e))

    def obtenerHijos(self):
        return self.__hijos
    
    def obtenerHijoPorDni(self, dni: int):
        if not isinstance(dni, int) or dni < 0:
            raise ValueError('El dni debe ser un entero positivo')
        for hijo in self.__hijos:
            if hijo.obtenerDni() == dni:
                return hijo
        return None
    
    def existeHijo(self, dni: int):
        if not isinstance(dni, int) or dni < 0:
            raise ValueError('El dni debe ser un entero positivo')
        return self.obtenerHijoPorDni(dni) != None
    
    def agregarHijo(self, hijo: Hijo):
        if not isinstance(hijo, Hijo):
            raise ValueError('El hijo debe ser una instancia de la clase Hijo')
        if not self.existeHijo(hijo.obtenerDni()):
            self.__hijos.append(hijo)
            self.__guardarHijos()
            return True
        return False
    
    def eliminarHijo(self, dni: int):
        if not isinstance(dni, int) or dni < 0:
            raise ValueError('El dni debe ser un entero positivo')
        for hijo in self.__hijos:
            if hijo.obtenerDni() == dni:
                self.__hijos.remove(hijo)
                self.__guardarHijos()
                return True
        return False
    
    def modificarHijo(self, dni: int, hijoActualizado: Hijo):
        if not isinstance(dni, int) or dni < 0:
            raise ValueError('El dni debe ser un entero positivo')
        if not isinstance(hijoActualizado, Hijo):
            raise ValueError('El Hijo debe ser una instancia de la clase Hijo')
        for i in range(len(self.__hijos)):
            if self.__hijos[i].obtenerDni() == dni:
                self.__hijos[i] = hijoActualizado
                self.__guardarHijos()
                return True
        return False
    
    