def buscar_numero(numero, lista):
    return numero in lista

lista_dados = [987654321, 2, 7654321, 56, 1234567, 1, 88888, 3, 42, 999999, 5,
               1000000000, 13, 101010, 7, 444, 9, 2, 13, 9]

print(buscar_numero(42, lista_dados))
print(buscar_numero(123, lista_dados))