
class Item:
    def __init__(self, nome):
        self.nome = nome

numeros = [987654321, 2, 7654321, 56, 1234567, 1, 88888, 3, 42, 999999, 5,
           1000000000, 13, 101010, 7, 444, 9, 2, 13, 9]

lista_de_objetos = [Item(numero) for numero in numeros]

def extrair_nomes(lista_objetos):
    return [obj.nome for obj in lista_objetos]

nomes = extrair_nomes(lista_de_objetos)
print(nomes)
