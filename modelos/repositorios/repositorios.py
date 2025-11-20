from modelos.repositorios.repositorio_Libros import RepositorioLibros
from modelos.repositorios.repositorio_hijos import RepositorioHijos

repo_libros=None
repo_hijos=None

def obtenerRepoLibros():
    global repo_libros
    if repo_libros==None:
        repo_libros=RepositorioLibros()
    return repo_libros

def obtenerRepoHijos():
    global repo_hijos
    if repo_hijos==None:
        repo_hijos=RepositorioHijos()
    return repo_hijos