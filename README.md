# Quanto custa imprimir uma peça?

Ferramenta de linha de comando para estimar o custo de uma impressão 3D a partir da massa e do tempo previstos no fatiador. Requer Python 3.8+ e usa apenas a biblioteca padrão.

## Exemplo de orçamento

Uma peça usa 50 g de filamento a R$ 80/kg e leva 2 h em uma impressora com potência média de 100 W. Neste cenário fictício, a energia custa R$ 1/kWh e a embalagem custa R$ 0,80.

```sh
python estimar.py --gramas 50 --preco-kg 80 --horas 2 --watts 100 --tarifa 1 --extras 0,80 --markup 100
```

| Componente | Resultado |
| --- | ---: |
| Filamento | R$ 4,00 |
| Energia | R$ 0,20 |
| Extras | R$ 0,80 |
| Custo total | R$ 5,00 |
| Preço com acréscimo de 100% | R$ 10,00 |

O cálculo usa a potência média durante a impressão. Inclua suportes e purga na massa total. O argumento opcional `--extras` permite somar embalagem, acabamento, mão de obra ou depreciação por peça. O markup é aplicado sobre o custo total. Use `python estimar.py --help` para consultar os parâmetros.
