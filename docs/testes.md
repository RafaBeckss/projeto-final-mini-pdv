# Volt PDV — documentação de testes

## Execução automatizada

Na raiz do repositório, execute:

```powershell
python -m unittest test_main -v
```

Os testes utilizam cópias temporárias de `main.py` e `produtos.json`, com um estoque de teste independente de cinco unidades por produto. Os cenários 05, 07 e 09 alteram somente os preços da cópia temporária para reproduzir os valores exigidos na atividade. O estoque real não é alterado.

## Resultados

Validação após a reorganização das pastas: **22 aprovados, 0 falhas e 0 erros**, em Python 3.13.5 (Linux). Os casos 01–09 correspondem aos cenários obrigatórios da atividade.

| ID | Cenário | Resultado esperado | Resultado obtido |
| --- | --- | --- | --- |
| CT01 | Compra abaixo de R$ 100 | R$ 50,00 sem desconto; baixa de 1 unidade | Aprovado |
| CT02 | Compra de exatamente R$ 100 | R$ 100,00 sem desconto; baixa de 2 unidades | Aprovado |
| CT03 | Compra acima de R$ 100 | R$ 135,00; alerta de estoque baixo | Aprovado |
| CT04 | Compra de R$ 200 | R$ 180,00 após desconto | Aprovado |
| CT05 | Duas unidades de R$ 30 | R$ 60,00 sem desconto | Aprovado |
| CT06 | Três unidades de R$ 50 | R$ 135,00 após desconto | Aprovado |
| CT07 | Produtos de R$ 20 e R$ 30 | R$ 50,00 sem desconto | Aprovado |
| CT08 | Finalização com n | Resumo e agradecimento exibidos | Aprovado |
| CT09 | Limite de R$ 100,01 | R$ 90,01 após desconto | Aprovado |
| CT10 | Catálogo | Produtos, preços e quantidades exibidos | Aprovado |
| CT11 | Carrinho com produtos diferentes | R$ 171,00; baixa de ambos os produtos | Aprovado |
| CT12 | Cancelamento | Estoque permanece inalterado | Aprovado |
| CT13 | Validações | Código inexistente, zero, negativo e excesso bloqueados | Aprovado |
| CT14 | Reserva repetida | Excesso bloqueado; saldo final zero | Aprovado |
| CT15 | Persistência e bloqueio | Produto esgotado permanece indisponível após reiniciar | Aprovado |
| CT16 | Confirmação inválida | Solicita confirmação novamente e aceita S com espaços | Aprovado |
| CT17 | Todos os produtos esgotados | Programa encerra antes de pedir cliente | Aprovado |
| CT18 | Headset de R$ 99 | R$ 99,00 sem desconto | Aprovado |
| CT19 | Carregador de R$ 100 | R$ 100,00 sem desconto | Aprovado |
| CT20 | Dois headsets | R$ 178,20 após desconto | Aprovado |
| CT21 | Dois carregadores | R$ 180,00 após desconto | Aprovado |
| CT22 | Headset e carregador | R$ 179,10 após desconto | Aprovado |

## Evidências anteriores da equipe

- [teste.md.green.jpeg](evidencias/teste.md.green.jpeg)
- [teste.md.jpeg](evidencias/teste.md.jpeg)

As imagens acima foram preservadas da cópia original. A aprovação da bateria automatizada foi verificada por uma nova execução após a reorganização.

## Limitações

Entradas não inteiras na quantidade ainda podem causar `ValueError`; esse cenário não está coberto como sucesso pela bateria atual. O programa pressupõe JSON válido e operação de um caixa por vez. Veja [controle-estoque.md](controle-estoque.md) para detalhes.
