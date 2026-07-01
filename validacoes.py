from datetime import datetime
from decimal import Decimal, InvalidOperation


def ler_int(texto):
    while True:
        valor = input(texto).strip()
        if valor.isdigit():
            return int(valor)
        print("Digite apenas numeros inteiros.")


def ler_int_maior_que_zero(texto):
    while True:
        numero = ler_int(texto)
        if numero > 0:
            return numero
        print("Digite um numero maior que zero.")


def ler_float(texto):
    while True:
        entrada = input(texto).strip().replace(",", ".")

        if entrada.count(".") > 1:
            print("Digite um valor valido.")
            continue

        partes = entrada.split(".")
        if not partes[0].isdigit() or len(partes[0]) > 6:
            print("Digite no maximo 6 numeros antes da virgula.")
            continue

        if len(partes) == 2 and (not partes[1].isdigit() or len(partes[1]) > 2):
            print("Digite no maximo 2 casas decimais.")
            continue

        try:
            valor = Decimal(entrada)
            if valor > 0:
                return float(valor)
            print("O valor deve ser maior que zero.")
        except InvalidOperation:
            print("Digite um valor valido.")


def ler_texto(texto, limite=20):
    while True:
        valor = input(texto).strip()
        texto_sem_espaco = valor.replace(" ", "")

        if valor == "":
            print("Esse campo nao pode ficar vazio.")
        elif len(valor) > limite:
            print(f"Digite no maximo {limite} caracteres.")
        elif not texto_sem_espaco.isalpha():
            print("Digite apenas letras na descricao.")
        else:
            return valor


def ler_sim_nao(texto):
    while True:
        valor = input(texto).strip().upper()
        if valor == "S" or valor == "N":
            return valor
        print("Digite apenas S ou N.")


def ler_opcao(texto, opcoes):
    while True:
        opcao = ler_int(texto)
        if opcao in opcoes:
            return opcao
        print("Opcao invalida.")


def ler_opcao_status():
    print("1 - Todos os pedidos")
    print("2 - Somente pedidos abertos")
    print("3 - Somente pedidos faturados")

    opcao = ler_opcao("Escolha o filtro: ", [1, 2, 3])

    if opcao == 2:
        return "A"
    elif opcao == 3:
        return "F"
    return "T"


def ler_opcao_tipo_relatorio():
    print("1 - Todos os tipos")
    print("2 - Bebida")
    print("3 - Comida")

    opcao = ler_opcao("Escolha o tipo: ", [1, 2, 3])

    if opcao == 2:
        return "1"
    elif opcao == 3:
        return "2"
    return "T"


def ler_tipo_produto():
    while True:
        tipo = ler_int("Tipo do produto 1-Bebida / 2-Comida: ")
        if tipo == 1 or tipo == 2:
            return tipo
        print("Tipo invalido. Use 1 para Bebida ou 2 para Comida.")


def ler_data(texto):
    while True:
        data = input(texto).strip()
        try:
            return datetime.strptime(data, "%d/%m/%Y")
        except ValueError:
            print("Data invalida. Use o formato dd/mm/aaaa.")
