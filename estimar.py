"""Estima custos diretos de uma peça impressa em 3D e aplica markup."""
import argparse
import math


def nao_negativo(texto):
    valor = float(texto.replace(",", "."))
    if not math.isfinite(valor) or valor < 0:
        raise argparse.ArgumentTypeError("use um número finito maior ou igual a zero")
    return valor


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for nome, ajuda in [
        ("gramas", "filamento total, incluindo suportes"),
        ("preco-kg", "preço do filamento em R$/kg"),
        ("horas", "tempo de impressão em horas"),
        ("watts", "potência média em watts"),
        ("tarifa", "tarifa de energia em R$/kWh"),
    ]:
        parser.add_argument("--" + nome, type=nao_negativo, required=True, help=ajuda)
    parser.add_argument("--extras", type=nao_negativo, default=0, help="outros custos por peça em R$")
    parser.add_argument("--markup", type=nao_negativo, default=0, help="acréscimo sobre o custo em %%")
    args = parser.parse_args()
    material = args.gramas * args.preco_kg / 1000
    energia = args.horas * args.watts * args.tarifa / 1000
    custo = material + energia + args.extras
    preco = custo * (1 + args.markup / 100)
    for rotulo, valor in [("Filamento", material), ("Energia", energia),
                          ("Extras", args.extras), ("Custo total", custo),
                          ("Preço com markup", preco)]:
        print(f"{rotulo}: R$ {valor:.2f}".replace(".", ","))


if __name__ == "__main__":
    main()
