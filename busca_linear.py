"""Busca linear: procura um valor olhando item por item.

A lista não precisa estar ordenada. Se o valor for encontrado,
a função devolve o índice dele. Se não for, devolve -1.
"""


def busca_linear(lista, alvo):
    for indice, item in enumerate(lista):
        if item == alvo:
            return indice
    return -1


if __name__ == "__main__":
    # O 30 está no final: índice 4, com 5 comparações.
    print(busca_linear([12, 7, 25, 7, 30], 30))

    # Tem dois números 3: a função para no primeiro, índice 1.
    print(busca_linear([8, 3, 9, 3], 3))

    # "Chinelo" não está na lista: devolve -1.
    produtos = ["Camiseta", "Calça jeans", "Tênis", "Boné", "Mochila", "Relógio"]
    print(busca_linear(produtos, "Chinelo"))
