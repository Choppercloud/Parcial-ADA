# Ejercicios de Estructuras de Datos en Python

**Estudiante:** Victoria Liceth Mulcue  
**Código:** 2278617-2724  
**Lenguaje:** Python 3

## 1. Descripción del proyecto

Este proyecto contiene la solución de dos ejercicios de programación de la plataforma HackerRank, relacionados con estructuras de datos.

Los ejercicios desarrollados son:

1. **Binary Search Tree: Insertion:** consiste en insertar elementos en un árbol binario de búsqueda, manteniendo el orden de sus nodos.
2. **Jesse and Cookies:** consiste en combinar galletas utilizando un Min-Heap hasta alcanzar un nivel mínimo de dulzura.

## 2. Requisitos

Para ejecutar los programas se necesita:

- Tener instalado Python 3.
- Tener Visual Studio Code o cualquier editor de código.
- Tener una terminal o consola de comandos.

La biblioteca `heapq`, utilizada en el segundo ejercicio, viene incluida en Python, por lo que no es necesario instalarla.

## 3. Descargar el proyecto

1. Entrar al repositorio de GitHub.
2. Presionar el botón **Code**.
3. Seleccionar **Download ZIP**.
4. Descomprimir la carpeta en el computador.
5. Abrir la carpeta desde Visual Studio Code.

## 4. Ejecución del ejercicio 1: Binary Search Tree – Insertion

1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Buscar el archivo `binary_search_tree.py`.
3. Abrir una terminal desde el menú Terminal → New Terminal.
4. Ejecutar el siguiente comando:

```bash
python binary_search_tree.py
```

El programa insertará los valores de prueba en el árbol binario de búsqueda y mostrará los elementos ordenados de menor a mayor.

**Resultado esperado:**

```text
Arbol en orden:
1 2 3 4 6 7 9
```

## 5. Ejecución del ejercicio 2: Jesse and Cookies

1. Abrir una terminal en la carpeta del proyecto.
2. Ejecutar el siguiente comando:

```bash
python jesse_cookies.py
```

3. Introducir los datos de entrada.

**Ejemplo de entrada:**

```text
6 7
1 2 3 9 10 12
```

La primera línea contiene la cantidad de galletas y la dulzura mínima requerida. La segunda línea contiene los niveles de dulzura de las galletas.

**Resultado esperado:**

```text
2
```

El resultado indica que se necesitan dos operaciones para que todas las galletas alcancen la dulzura mínima.

## 6. Estructuras de datos utilizadas

| Ejercicio                     | Estructura de datos       |
| ----------------------------- | ------------------------- |
| Binary Search Tree: Insertion | Árbol binario de búsqueda |
| Jesse and Cookies             | Min-Heap                  |

## 7. Complejidad computacional

**Binary Search Tree: Insertion**

- Mejor caso: O(1).
- Caso promedio: O(log n), si el árbol está relativamente equilibrado.
- Peor caso: O(n).
- Espacio auxiliar: O(h), donde h es la altura del árbol.

**Jesse and Cookies**

- Construcción del Min-Heap: O(n).
- Complejidad temporal total: O(n log n).
- Complejidad espacial: O(n).

## 8. Autor

**Victoria Liceth Mulcue**  
Código: 2278617-2724

Proyecto académico desarrollado en Python para la asignatura Fundamentos de Análisis y Diseño de Algoritmos.
