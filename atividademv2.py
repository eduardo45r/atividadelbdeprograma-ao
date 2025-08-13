def segundo_maior(lista):
    
    numeros_unicos = list(set(lista))
    
    if len(numeros_unicos) < 2:
        return None
    
    numeros_ordenados = sorted(numeros_unicos, reverse=True)
    
    return numeros_ordenados[1]

numeros = [987654321, 56, 1234567, 1, 88888, 3, 42, 999999, 5, 1000000000, 13, 101010, 7, 444, 9, 2, 13, 9]

segundo = segundo_maior(numeros)
print("O segundo maior número é:", segundo)