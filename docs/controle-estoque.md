# Volt PDV — controle de estoque (implementação direta)

Esta versão parte do repositório original da NetByte. O fluxo de vendas e a regra de desconto de 10% para compras acima de R$ 100,00 foram preservados. O `main.py` recebeu somente acréscimos: 79 linhas adicionadas, nenhuma removida. O README e o código original dos colegas foram preservados. O catálogo está sincronizado com os preços da equipe: código 3 (R$ 99,00) e código 18 (R$ 100,00). Os arquivos do programa foram movidos para a raiz sem alteração de conteúdo nesta reorganização.

## Executar no VS Code

Abra a pasta `projeto-final-mini-pdv` extraída do ZIP. No terminal PowerShell, a partir dessa pasta:

```powershell
python main.py
```

O estoque inicial de demonstração tem 10 unidades de cada um dos 20 produtos. As quantidades podem ser ajustadas em `estoque.json` antes de iniciar o programa. A seleção reserva unidades em memória; somente uma venda confirmada grava o saldo. Uma compra cancelada não modifica o JSON. O limite de alerta de estoque baixo é de 1 a 3 unidades.

## Testes automatizados

Na raiz do repositório, execute:

```powershell
python -m unittest test_main -v
```

Os testes executam cópias temporárias do programa e do catálogo, com cinco unidades de cada produto, sem alterar o estoque real. Nos cenários 05, 07 e 09, preços de teste são definidos exclusivamente no catálogo temporário para reproduzir os valores exigidos na atividade.

Resultado após a reorganização: **22 testes aprovados**, Python 3.13.5, ambiente Linux. Consulte [testes.md](testes.md) para os cenários e resultados. Recomenda-se repetir no Windows antes de integrar à equipe.

| Testes | Cobertura |
| --- | --- |
| 01–09 | Cenários de desconto, quantidade, múltiplos produtos e encerramento exigidos na atividade |
| 10–11 | Catálogo e carrinho com produtos diferentes |
| 12–14 | Cancelamento, validações e reserva acumulada |
| 15–17 | Persistência, esgotamento, confirmação e estoque totalmente indisponível |
| 18–22 | Novos preços: R$ 99,00, R$ 100,00, compras com desconto e combinação dos dois produtos |

## Git e integração

O histórico Git da cópia enviada foi preservado, incluindo os commits dos colegas até `94ec2e3`, e a branch local `feature/controle-estoque-direto` continua ativa. Nenhum novo commit ou push foi realizado durante a reorganização.

A partir da raiz do repositório, use `git status`, `git branch` e `git log --oneline -12` para conferir a situação. Antes do `git add`, o Git pode mostrar os caminhos antigos como excluídos e os novos como não rastreados. Isso é esperado após a movimentação de arquivos; os conteúdos do programa, do catálogo, do estoque e dos testes foram preservados integralmente.

O protótipo inicial está em `docs/historico/Iniciodoprojeto.py`, e as evidências anteriores estão em `docs/evidencias/`. A pasta `apresentacao/` está reservada para o PDF final. O fluxograma, a imagem de demonstração e a apresentação PDF não estavam na cópia enviada e ainda precisam ser adicionados pela equipe.

## Limitações preservadas e escopo

A conversão original `int(input(...))` foi mantida sem alteração de linha: letras, entradas vazias e decimais no campo de quantidade ainda podem causar `ValueError`. Os testes aprovados não cobrem esse comportamento como sucesso. A validação de quantidades inteiras negativas, zero ou acima do estoque está implementada. O programa pressupõe arquivos JSON válidos e uma única execução de caixa por vez; não é um sistema de estoque concorrente. Não foram adicionados módulos separados de estoque nem arquivos experimentais.
