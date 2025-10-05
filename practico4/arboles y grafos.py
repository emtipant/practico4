# Árbol
#class Nodo:
 #def __init__(self, valor):
 #self.valor = valor
 #self.hijos = []

#class Arbol:
 #def __init__(self, raiz):
 #self.raiz = Nodo(raiz)

 #def agregar_hijo(self, padre, hijo):
 #nodo_padre = self.buscar_nodo(padre)
 #if nodo_padre:
 #nodo_padre.hijos.append(Nodo(hijo))

 #def buscar_nodo(self, valor):
 #return self._buscar_nodo(self.raiz, valor)

 #def _buscar_nodo(self, nodo, valor):
 #if nodo.valor == valor:
 #return nodo
 #for hijo in nodo.hijos:
 #nodo_encontrado = self._buscar_nodo(hijo, valor)
 #if nodo_encontrado:
 #return nodo_encontrado
 #return None

# Grafo
#class Grafo:
 #def __init__(self):
 #self.nodos = {}

 #def agregar_nodo(self, valor):
 #self.nodos[valor] = []

 #def agregar_arista(self, nodo1, nodo2):
 #if nodo1 in self.nodos and nodo2 in self.nodos:
 #self.nodos[nodo1].append(nodo2)
 #self.nodos[nodo2].append(nodo1)

# Crear árbol y grafo
#arbol = Arbol("A")
#arbol.agregar_hijo("A", "B")
#arbol.agregar_hijo("A", "C")
#arbol.agregar_hijo("B", "D")
#arbol.agregar_hijo("B", "E")
#arbol.agregar_hijo("C", "F")

#grafo = Grafo()
#grafo.agregar_nodo("A")
#grafo.agregar_nodo("B")
#grafo.agregar_nodo("C")
#grafo.agregar_nodo("D")
#grafo.agregar_nodo("E")
#grafo.agregar_arista("A", "B")
#grafo.agregar_arista("A", "C")
#grafo.agregar_arista("B", "D")
#grafo.agregar_arista("C", "E")

# Realizar recorridos y búsquedas
#def dfs_arbol(nodo):
 #print(nodo.valor)
 #for hijo in nodo.hijos:
 #dfs_arbol(hijo)

#def bfs_arbol(nodo):
 #cola = [nodo]
 #while cola:
 #nodo_actual = cola.pop(0)
 #print(nodo_actual.valor)
 #for hijo in nodo_actual.hijos:
 #cola.append(hijo)

#def dfs_grafo(nodo, visitados):
 #visitados.add(nodo)
 #print(nodo)
 #for vecino in grafo.nodos[nodo]:
 #if vecino not in visitados:
 #dfs_grafo(vecino, visitados)

#def bfs_grafo(nodo):
 #visitados = set()
 #cola = [nodo]
 #visitados.add(nodo)
 #while cola:
 #nodo_actual = cola.pop(0)
 #print(nodo_actual)
 #for vecino in grafo.nodos[nodo_actual]:
 #if vecino not in visitados:
 #cola.append(vecino)
 #visitados.add(vecino)
#print("Recorrido en profundidad del árbol:")
#dfs_arbol(arbol.raiz)

#print("Recorrido en amplitud del árbol:")
#bfs_arbol(arbol.raiz)

#print("Recorrido en profundidad del grafo:")
#dfs_grafo("A", set())

#print("Recorrido en amplitud del grafo:")
#bfs_grafo("A")
