import os
import sys
from src.models.nodo_hoja import NodoHoja
from src.arbol_merkle import ArbolMerkle


def mostrar_menu():
    print("\n=== Árbol de Merkle ===")
    print("1. Crear un árbol de Merkle")
    print("2. Mostrar árbol de Merkle")
    print("3. Consultar la raíz del árbol")
    print("4. Consultar el hash de un dato específico")
    print("5. Generar prueba de inclusión de un dato")
    print("6. Verificar un dato contra la raíz")
    print("7. Salir")


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


def crear_arbol():
    datos = []
    print("\nIngrese los datos para el árbol de Merkle (deje vacío y presione Enter para finalizar):")
    while True:
        dato = input("Dato: ").strip()
        if not dato:
            break
        datos.append(dato)

    if not datos:
        print("No se ingresaron datos. No se puede crear un árbol vacío.")
        return None

    try:
        arbol = ArbolMerkle(datos)
        print("Árbol de Merkle creado.")
        return arbol
    except ValueError as e:
        print(f"Error al crear el árbol: {e}")
        return None


def consultar_hash_dato(arbol: ArbolMerkle):
    dato = input("Ingrese el dato para consultar su hash: ").strip()
    if not dato:
        print("No se ingresó ningún dato.")
        return
    nodo_hoja_temporal = NodoHoja(dato)
    hash_dato = nodo_hoja_temporal.calcular_hash
    print(f"Hash del dato '{dato}': {hash_dato}")


def mostrar_hojas(arbol: ArbolMerkle):
    for i, dato in enumerate(arbol.datos, start=1):
        print(f"  {i}. {dato}")


def mostrar_prueba(prueba):
    if not prueba:
        print("  (prueba vacía: el árbol tiene una sola hoja, su hash es la raíz)")
    for paso, (hash_hermano, lado) in enumerate(prueba, start=1):
        print(f"  Paso {paso}: hermano a la {lado} -> {hash_hermano[:16]}...")


def generar_prueba_dato(arbol: ArbolMerkle):
    dato = input("Ingrese el dato del cual generar la prueba: ").strip()
    if dato not in arbol.datos:
        print("Ese dato no pertenece al árbol.")
        return
    indice = arbol.datos.index(dato)
    prueba = arbol.generar_prueba(indice)
    print(f"\nPrueba de inclusión de '{dato}' (hoja {indice + 1}):")
    mostrar_prueba(prueba)
    valido = arbol.verificar_dato(dato, prueba)
    print(f"Verificación contra la raíz: {'VÁLIDA' if valido else 'INVÁLIDA'}")


def verificar_dato_contra_raiz(arbol: ArbolMerkle):
    print("Se comprobará si un dato es realmente el de una posición del árbol,")
    print("recalculando la raíz con la prueba de esa posición.")
    print("\nHojas del árbol:")
    mostrar_hojas(arbol)
    try:
        posicion = int(input("\n1) ¿En qué posición debería estar el dato?: ").strip())
        prueba = arbol.generar_prueba(posicion - 1)
    except (ValueError, IndexError):
        print("Posición inválida.")
        return
    dato = input("2) ¿Qué dato se afirma que está ahí? (pruebe también uno alterado): ").strip()
    print("\nPrueba usada:")
    mostrar_prueba(prueba)
    valido = arbol.verificar_dato(dato, prueba)
    if valido:
        print(f"Resultado: VÁLIDO. La raíz recalculada coincide con la raíz del árbol: '{dato}' está en la posición {posicion}.")
    else:
        print(f"Resultado: INVÁLIDO. La raíz recalculada NO coincide: '{dato}' no es el dato de la posición {posicion}.")


def main():
    arbol_actual = None 

    while True:
        mostrar_menu()
        opcion = input("Selecione una opción (1-7): ").strip()

        if opcion == "1":
            arbol_actual = crear_arbol()

        elif opcion == "2":
            print("\n--- Estructura Gráfica del Árbol de Merkle ---")
            if arbol_actual is None:
                print("Primero debe crear un Árbol de Merkle (Opción 1).")
            else:
                print(arbol_actual.mostrar_grafico())

        elif opcion == "3":
            print("\n--- Raíz del Árbol de Merkle ---")
            if arbol_actual is None:
                print("Primero debe crear un Árbol de Merkle (Opción 1).")
            else:
                print(f"Hash de la raíz: {arbol_actual.obtener_raiz}")

        elif opcion == "4":
            print("\n--- Consultar Hash de un Dato Específico ---")
            if arbol_actual is None:
                print("Primero debe crear un Árbol de Merkle (Opción 1).")
            else:
                consultar_hash_dato(arbol_actual)

        elif opcion == "5":
            print("\n--- Generar Prueba de Inclusión ---")
            if arbol_actual is None:
                print("Primero debe crear un Árbol de Merkle (Opción 1).")
            else:
                generar_prueba_dato(arbol_actual)

        elif opcion == "6":
            print("\n--- Verificar un Dato contra la Raíz ---")
            if arbol_actual is None:
                print("Primero debe crear un Árbol de Merkle (Opción 1).")
            else:
                verificar_dato_contra_raiz(arbol_actual)

        elif opcion == "7":
            limpiar_pantalla()
            print("Saliendo...")
            sys.exit(0)

        else:
            print("Opción no válida. Ingrese un número entre 1 y 7.")


if __name__ == '__main__':
    main()