# Segundo parcial - Tema 2

## API de libros para la Taberna de Moe

Moe deseaba implementar en su taberna un sector dedicado a los hijos de sus clientes, y a pedido de Lisa incorporará material de lectura tanto en formato físico como digital.
Para ello, Moe necesito una API que le permita gestionar los libros.
Los libros tienen un ISBN que los identifica, un título, el autor, la editorial, un precio y una cantidad en stock. 
Los libros físicos también poseen datos sobre sus dimensiones: alto, ancho y grosor, si posee tapa dura o no, y su peso. En cambio, los libros digitales mantienen información del formato del libro, su tamaño en MB y si poseen protección de copia o no.
Los libros están modelados de la siguiente manera:

![Diagrama de clases](img/diagrama-clases.jpg)

Moe implemento con un programador experimentado en su taberna una API que le permita gestionar los libros y funciono muy bien.

### Tarea
El programador de Moe se fue a trabajar al extranjero y cuando Moe quiso expandir su api te busco como reemplazo. Tu tarea es expandir la api para que mantenga un listado del libro preferido de los hijos de sus clientes

1. Completá el código que falta para que la API funcione. 

# Descripción de la API

La API de libros ya permite realizar las siguientes operaciones:

1. *Crear un libro*: Crear un nuevo libro ya sea fisico o digital proporcionando los atributos necesarios como ISBN, titulo, autor, etc.
2. *Obtener todos los libros*: Recuperar una lista de todos los libros almacenados en el sistema.
3. *Obtener un libro por ISBN*: Recuperar los detalles de un libro específico utilizando su ISBN.
4. *Actualizar un libro*: Modificar los atributos de un libro existente. No se puede modificar el ISBN.
5. *Eliminar un libro*: Eliminar un libro del sistema utilizando su ISBN.



**La expansión implica que tenga las siguientes operaciones:**

1. **Crear un hijo**: Crear un nuevo hijo proporcionando los atributos necesarios como DNI, nombre, apellido, nombre del padre y libro preferido.
2. **Obtener todos los hijos**: Recuperar una lista de todos los hijos almacenados en el sistema.
3. **Obtener un hijo por DNI**: Recuperar los detalles de un hijo específico utilizando su DNI.
4. **Actualizar un hijo**: Modificar los atributos de un hijo existente. No se puede modificar el DNI.
5. **Eliminar un hijo**: Eliminar un hijo del sistema utilizando su DNI.


### Requisitos

- Asegurate de que todas las operaciones CRUD funcionen correctamente. Para ello deberás crear el entorno virtual, activarlo e instalarle Flask.
- Implementa todas las operaciones CRUD para el hijo.

¡Buena suerte y manos a la obra!