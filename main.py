def busqueda_binaria(lista, objetivo):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == objetivo:
            return medio
        
        if lista[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    
    return -1  # No encontrado


# Ejemplo de uso
lista = [1, 3, 5, 7, 9, 11, 15]
numero_buscado = 7

resultado = busqueda_binaria(lista, numero_buscado)
print("Resultado:", resultado)
