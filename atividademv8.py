def contar_ocorrencias(lista, valor):
    return lista.count(valor)

lista_dados = [987654321, 2, 7654321, 56, 1234567, 1, 88888, 3, 42, 999999, 5,
               1000000000, 13, 101010, 7, 444, 9, 2, 13, 9]

print(contar_ocorrencias(lista_dados, 13))
print(contar_ocorrencias(lista_dados, 2))
print(contar_ocorrencias(lista_dados, 999))
