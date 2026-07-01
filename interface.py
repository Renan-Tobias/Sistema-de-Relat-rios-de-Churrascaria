from lib.validacoes import ler_opcao


def linha():
    print("=" * 45)


def cabecalho(texto):
    linha()
    print(texto.center(45))
    linha()


def menu_principal():
    cabecalho("SISTEMA DA CHURRASCARIA")
    print("1 - Produto")
    print("2 - Pedidos")
    print("3 - Relatorios")
    print("4 - Sair")
    linha()
    return ler_opcao("Escolha uma opcao: ", [1, 2, 3, 4])


def menu_produtos():
    cabecalho("PRODUTO")
    print("1 - Cadastro de produto")
    print("2 - Listagem de produto")
    print("3 - Voltar ao menu principal")
    linha()
    return ler_opcao("Escolha uma opcao: ", [1, 2, 3])


def menu_pedidos():
    cabecalho("PEDIDOS")
    print("1 - Lancar pedido")
    print("2 - Fechamento de mesa")
    print("3 - Voltar ao menu principal")
    linha()
    return ler_opcao("Escolha uma opcao: ", [1, 2, 3])


def menu_relatorios():
    cabecalho("RELATORIOS")
    print("1 - Faturamento geral entre datas")
    print("2 - Faturamento por tipo de produto")
    print("3 - Produto mais vendido")
    print("4 - Produto menos vendido")
    print("5 - Voltar ao menu principal")
    linha()
    return ler_opcao("Escolha uma opcao: ", [1, 2, 3, 4, 5])
