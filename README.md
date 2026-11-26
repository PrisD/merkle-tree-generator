# Merkle Tree Generator

Generador interactivo de **árboles de Merkle** desarrollado en Python con
enfoque de programación orientada a objetos.

## Proyecto Final

- **Materia:** Lenguajes, computabilidad y Aplicaciones Modernas
- **Institución:** Universidad Tecnológica Nacional - Facultad Regional Delta
- **Proyecto seleccionado:** N°27 - Árboles de Merkle y Blockchain
- **Lenguaje:** Python 3.12.1
- **Alumna:** Priscila Belén Della Vecchia

## Descripción

La aplicación construye un árbol de Merkle a partir de una lista de datos
introducidos desde una consola interactiva. Cada dato se representa como un
nodo hoja y se procesa mediante hashes SHA-256 hasta obtener la raíz del
árbol.

El proyecto utiliza el patrón de diseño **Composite**, que permite tratar
las hojas y los nodos internos mediante una interfaz común.

## Funcionamiento

1. Cada hoja calcula el hash de su dato: `SHA256(dato)`.
2. Cada nodo interno combina los hashes de sus hijos:
   `SHA256(hash_hijo_izquierdo + hash_hijo_derecho)`.
3. Si la cantidad de nodos es impar, se duplica el último nodo de esa capa.
4. El proceso continúa hasta que queda un único nodo: la raíz de Merkle.

## Requisitos

- Python 3.12 o posterior
- No se requieren paquetes externos

## Ejecutar el programa

Desde una terminal de PowerShell, ubicada en la carpeta del proyecto:

```powershell
cd "C:\Users\prisc\Documents\GitHub\merkle-tree-generator"
python main.py
```

Al iniciar se muestra un menú con estas opciones:

1. Crear un árbol de Merkle.
2. Mostrar la estructura gráfica del árbol.
3. Consultar el hash raíz.
4. Consultar el hash de un dato específico.
5. Generar la prueba de inclusión (Merkle proof) de un dato y verificarla.
6. Verificar un dato contra la raíz usando la prueba de una hoja (con un dato
   alterado la verificación falla).
7. Salir y limpiar la consola.

### Pruebas de inclusión

Una prueba es la lista de hashes hermanos (con su lado, izquierda o derecha)
que van desde una hoja hasta la raíz. Quien verifica recalcula la raíz con
`ArbolMerkle.verificar_prueba(dato, prueba, raiz)` sin necesitar el resto de
los datos.

## Ejecutar las pruebas

Las pruebas automatizadas utilizan el módulo `unittest` incluido en Python:

```powershell
python -m unittest discover -s tests -v
```

También puede comprobarse la sintaxis de todos los archivos:

```powershell
python -m compileall .
```

## Estructura del proyecto

```text
merkle-tree-generator/
├── main.py
├── README.md
├── src/
│   ├── arbol_merkle.py
│   ├── nodo_interface.py
│   └── models/
│       ├── nodo_hoja.py
│       └── nodo_interno.py
└── tests/
    └── test_merkle_tree.py
```