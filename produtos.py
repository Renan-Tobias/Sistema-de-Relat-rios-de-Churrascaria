from lib.arquivos import ARQUIVO_PRODUTOS, ler_csv, gravar_linha, proximo_id
from lib.validacoes import ler_float, ler_texto, ler_tipo_produto


def nome_tipo(tipo):
    if str(tipo) == "1":
        return "Bebida"
    return "Comida"


def buscar_produto(id_produto):
    produtos = ler_csv(ARQUIVO_PRODUTOS)

    for produto in produtos:
        if produto["id_produto"] == str(id_produto):
            return produto

    return None


def cadastrar_produto():
    print("\nCADASTRO DE PRODUTO")

    id_produto = proximo_id(ARQUIVO_PRODUTOS, "id_produto")
    print(f"ID automatico do produto: {id_produto}")

    tipo = ler_tipo_produto()
    descricao = ler_texto("Descricao do produto: ", 20)
    valor = ler_float("Valor unitario: ")

    produto = {
        "id_produto": id_produto,
        "id_tipo_produto": tipo,
        "descricao": descricao,
        "valor": f"{valor:.2f}"
    }

    gravar_linha(ARQUIVO_PRODUTOS, produto)
    print("Produto cadastrado com sucesso!")


def listar_produtos():
    produtos = ler_csv(ARQUIVO_PRODUTOS)

    print("\nID | TIPO | DESCRICAO | VALOR UNITARIO")

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        print(
            f'{produto["id_produto"]} | '
            f'{nome_tipo(produto["id_tipo_produto"])} | '
            f'{produto["descricao"]} | '
            f'R$ {float(produto["valor"]):.2f}'
        )
