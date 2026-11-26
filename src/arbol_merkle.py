import hashlib
from typing import List, Tuple
from src.nodo_interface import NodoInterfaz
from src.models.nodo_hoja import NodoHoja
from src.models.nodo_interno import NodoInterno

""" Clase que representa un árbol de Merkle """

IZQUIERDA = "izquierda"
DERECHA = "derecha"

# Cada paso de una prueba: (hash del nodo hermano, lado en el que está el hermano)
Prueba = List[Tuple[str, str]]


class ArbolMerkle:

    def __init__(self, datos: List[str]):
        if not datos:
            raise ValueError("La lista de datos no puede estar vacía.")
        self.datos = datos
        self._capas: List[List[NodoInterfaz]] = []
        self.raiz: NodoInterfaz = self._construir_arbol(datos) 

    def _construir_arbol(self, datos: List[str]) -> NodoInterfaz:
        capa_actual: List[NodoInterfaz] = [NodoHoja(dato) for dato in datos]
        self._capas = []

        while len(capa_actual) > 1:
            if len(capa_actual) % 2 != 0:
                capa_actual.append(capa_actual[-1])

            self._capas.append(capa_actual)
            nueva_capa: List[NodoInterfaz] = []

            for i in range(0, len(capa_actual), 2):
                hijo_izquierdo = capa_actual[i]
                hijo_derecho = capa_actual[i + 1]
                
                nodo_padre = NodoInterno(hijoIzquierdo=hijo_izquierdo, hijoDerecho=hijo_derecho)
                nueva_capa.append(nodo_padre)

            capa_actual = nueva_capa

        return capa_actual[0]

    def generar_prueba(self, indice: int) -> Prueba:
        """Devuelve el camino de hashes hermanos desde la hoja `indice` hasta la raíz."""
        if not 0 <= indice < len(self.datos):
            raise IndexError(f"Índice fuera de rango: {indice}")

        prueba: Prueba = []
        for capa in self._capas:
            indice_hermano = indice ^ 1
            lado = IZQUIERDA if indice_hermano < indice else DERECHA
            prueba.append((capa[indice_hermano].calcular_hash, lado))
            indice //= 2
        return prueba

    @staticmethod
    def verificar_prueba(dato: str, prueba: Prueba, raiz: str) -> bool:
        """Recalcula la raíz a partir del dato y la prueba, y la compara con `raiz`."""
        hash_actual = NodoHoja(dato).calcular_hash
        for hash_hermano, lado in prueba:
            if lado == IZQUIERDA:
                combinado = hash_hermano + hash_actual
            elif lado == DERECHA:
                combinado = hash_actual + hash_hermano
            else:
                return False
            hash_actual = hashlib.sha256(combinado.encode('utf-8')).hexdigest()
        return hash_actual == raiz

    def verificar_dato(self, dato: str, prueba: Prueba) -> bool:
        return self.verificar_prueba(dato, prueba, self.obtener_raiz)

    @property
    def obtener_raiz(self) -> str:
        return self.raiz.calcular_hash
    
    def mostrar_grafico(self) -> str:
        return self.raiz.mostrar_grafico()