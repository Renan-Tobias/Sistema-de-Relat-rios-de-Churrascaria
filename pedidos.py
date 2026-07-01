from datetime import datetime

from lib.arquivos import ARQUIVO_PEDIDOS, ARQUIVO_PRODUTOS, ler_csv, gravar_linha, proximo_id
from lib.produtos import listar_produtos, buscar_produto
from lib.validacoes import ler_int, ler_int_maior_que_zero, ler_opcao


def mesas_abertas():
    pedidos = ler_csv(ARQUIVO_PEDIDOS)
    mesas = []

    for pedido in pedidos:
        if pedido["status_pedido"] == "A" and pedido["mesa"] not in mesas:
            mesas.append(pedido["mesa"])

    return mesas


def proxima_mesa():
    pedidos = ler_csv(ARQUIVO_PEDIDOS)
    maior = 0

    for pedido in pedidos:
        if pedido["mesa"].isdigit():
            maior = max(maior, int(pedido["mesa"]))

    return maior + 1


def escolher_mesa():
    abertas = mesas_abertas()

    print("\n1 - Abrir nova mesa automaticamente")
    if len(abertas) > 0:
        print("2 - Usar mesa aberta")
        opcao = ler_opcao("Escolha: ", [1, 2])
    else:
        opcao = ler_opcao("Escolha: ", [1])

    if opcao == 1:
        mesa = proxima_mesa()
        print(f"Mesa criada automaticamente: {mesa}")
        return mesa

    print("\nMESAS ABERTAS")
    for mesa in abertas:
        print(f"Mesa {mesa}")

    while True:
        mesa = ler_int("Numero da mesa aberta: ")
        if str(mesa) in abertas:
            return mesa
        print("Mesa aberta nao encontrada.")


def lancar_pedido():
    print("\nLANCAR PEDIDO")

    produtos = ler_csv(ARQUIVO_PRODUTOS)
    if len(produtos) == 0:
        print("Cadastre produtos antes de lancar pedidos.")
        return

    mesa = escolher_mesa()

    listar_produtos()

    id_produto = ler_int("\nID do produto: ")
    produto = buscar_produto(id_produto)

    if produto is None:
        print("Produto nao encontrado.")
        return

    quantidade = ler_int_maior_que_zero("Quantidade: ")

    valor_unitario = float(produto["valor"])
    valor_total = valor_unitario * quantidade

    pedido = {
        "id_pedido": proximo_id(ARQUIVO_PEDIDOS, "id_pedido"),
        "data": datetime.now().strftime("%d/%m/%Y"),
        "mesa": mesa,
        "id_produto": produto["id_produto"],
        "id_tipo_produto": produto["id_tipo_produto"],
        "qtd": quantidade,
        "valor_unitario": f"{valor_unitario:.2f}",
        "valor_total": f"{valor_total:.2f}",
        "status_pedido": "A"
    }

    gravar_linha(ARQUIVO_PEDIDOS, pedido)

    print("Pedido lancado com sucesso!")
    print(f"Mesa: {mesa}")
    print(f"Total do item: R$ {valor_total:.2f}")
