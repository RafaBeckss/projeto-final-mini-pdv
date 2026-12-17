<div align="center">
  <img src="assets/banner.png" alt="Volt PDV — NetByte, conectando empresas, pessoas e máquinas" width="100%">

  <h1>Volt PDV</h1>
  <p><strong>Da escolha do produto à confirmação da venda.</strong></p>
  <p>Um ponto de venda em Python, com catálogo digital, controle de estoque e confirmação de vendas.</p>

  <img alt="Python 3" src="https://img.shields.io/badge/PYTHON-3-713E91?style=flat-square&amp;logo=python&amp;logoColor=white">
  <img alt="JSON" src="https://img.shields.io/badge/DADOS-JSON-713E91?style=flat-square&amp;logo=json&amp;logoColor=white">
  <img alt="Projeto acadêmico" src="https://img.shields.io/badge/TECH%20PARA%20TODOS-TURMA%2011-713E91?style=flat-square">

  <p><sub>NETBYTE &nbsp; / &nbsp; UNIDOS DA TECH &nbsp; / &nbsp; ESCOLA DA NUVEM</sub></p>
  <p>
    <a href="#01--a-netbyte">Empresa</a> &nbsp;·&nbsp;
    <a href="#02--o-volt-pdv">Sistema</a> &nbsp;·&nbsp;
    <a href="#03--regras-de-negócio">Regras</a> &nbsp;·&nbsp;
    <a href="#05--como-executar">Executar</a> &nbsp;·&nbsp;
    <a href="#06--validação-funcional">Validação</a> &nbsp;·&nbsp;
    <a href="#09--unidos-da-tech">Equipe</a>
  </p>
</div>

---

<table>
  <tr>
    <td align="center" width="25%"><h2>20</h2><sub>PRODUTOS NO CATÁLOGO</sub></td>
    <td align="center" width="25%"><h2>10%</h2><sub>DESCONTO CONDICIONAL</sub></td>
    <td align="center" width="25%"><h2>3</h2><sub>UNIDADES: LIMITE DE ESTOQUE BAIXO</sub></td>
    <td align="center" width="25%"><h2>0</h2><sub>DEPENDÊNCIAS EXTERNAS</sub></td>
  </tr>
</table>

## 01 / A NetByte

<table>
  <tr>
    <td width="25%" align="center"><img src="assets/logo.png" alt="Logotipo NetByte" width="180"></td>
    <td><strong>Uma loja feita por pessoas de tecnologia, para pessoas de tecnologia.</strong><br><br>A NetByte nasceu da ideia de aproximar conhecimento técnico e experiência de compra. Sua proposta é orientar cada cliente na escolha de equipamentos compatíveis com suas necessidades, considerando desempenho, qualidade e custo-benefício — da montagem de um setup à rotina profissional.</td>
  </tr>
</table>

A empresa fictícia atende profissionais de TI, estudantes, gamers, entusiastas de hardware e consumidores interessados em eletrônicos. Seu catálogo reúne periféricos, componentes, armazenamento, monitores, smartphones, tablets e acessórios.

**Propósito:** tornar a compra de tecnologia mais consciente, acessível e alinhada às necessidades de quem a utiliza.

## 02 / O Volt PDV

O **Volt PDV** é um sistema de ponto de venda desenvolvido para o projeto final da formação Tech para Todos, da Escola da Nuvem. Executado no terminal, organiza a operação de venda da NetByte desde a consulta ao catálogo até a atualização do estoque.

**O desafio.** Sem um PDV, a conferência manual de preços, quantidades e descontos pode gerar inconsistências no atendimento e no controle de produtos disponíveis.

**A solução.** Centralizar a operação em um programa Python que consulta um catálogo JSON, calcula valores automaticamente, valida a disponibilidade e registra a baixa somente quando a venda é confirmada.

| Operação de venda | Controle de estoque |
| :--- | :--- |
| Identificação do cliente | Consulta das quantidades por código |
| Catálogo com 20 produtos e preços | Bloqueio de produtos inexistentes ou esgotados |
| Seleção de múltiplos produtos | Bloqueio de quantidades zero ou negativas |
| Cálculo de subtotal e total acumulado | Bloqueio de quantidades acima do saldo |
| Desconto automático de 10% | Reserva em memória, inclusive em seleções repetidas |
| Resumo, confirmação ou cancelamento | Baixa persistente em JSON e alertas de disponibilidade |

A implementação atual mantém a lógica de estoque diretamente no `main.py`, preservando a regra de desconto da equipe. Os dados do catálogo e as quantidades ficam separados em arquivos JSON.

## 03 / Regras de negócio

### Política de desconto

O desconto de **10%** é aplicado somente quando o total bruto da compra é **superior a R$ 100,00**. Compras de exatamente R$ 100,00 não recebem desconto.

```text
subtotal   = preço unitário × quantidade
total      = soma dos subtotais
desconto   = total × 0,10, se total > 100; caso contrário, 0
valor final = total − desconto
```

| Cenário | Total bruto | Desconto | Total a pagar |
| :--- | ---: | ---: | ---: |
| 1 Mouse Gamer RGB | R$ 50,00 | R$ 0,00 | R$ 50,00 |
| 1 Headset Gamer | R$ 99,00 | R$ 0,00 | R$ 99,00 |
| 1 Carregador Turbo | R$ 100,00 | R$ 0,00 | R$ 100,00 |
| 3 Mouses Gamer | R$ 150,00 | R$ 15,00 | R$ 135,00 |
| 2 Headsets Gamer | R$ 198,00 | R$ 19,80 | R$ 178,20 |
| 2 Carregadores Turbo | R$ 200,00 | R$ 20,00 | R$ 180,00 |
| 1 Headset + 1 Carregador | R$ 199,00 | R$ 19,90 | R$ 179,10 |

### Disponibilidade e baixa de estoque

| Saldo restante | Comportamento |
| :--- | :--- |
| 4 unidades ou mais | Estoque atualizado normalmente |
| 1 a 3 unidades | Alerta de estoque baixo após confirmação |
| 0 unidades | Alerta de esgotamento e bloqueio de novas seleções |

A quantidade solicitada é reservada em memória durante a compra. Isso impede que o mesmo produto seja selecionado repetidamente acima da disponibilidade. Se o cliente cancelar, o arquivo original permanece inalterado. Se confirmar, o programa grava os dados em um arquivo temporário e utiliza `os.replace()` para substituir o estoque anterior. Em caso de falha de gravação, a venda não é confirmada.

<details>
<summary><strong>Consultar o catálogo completo da NetByte</strong></summary>

| Código | Produto | Preço unitário |
| :---: | :--- | ---: |
| 1 | Mouse Gamer RGB | R$ 50,00 |
| 2 | Teclado Mecânico Switch Blue | R$ 140,00 |
| 3 | Headset Gamer 7.1 Surround | R$ 99,00 |
| 4 | Mousepad Speed Extra Grande | R$ 35,00 |
| 5 | Processador AMD Ryzen 5 | R$ 650,00 |
| 6 | Placa de Vídeo RTX 3060 | R$ 1.850,00 |
| 7 | Memória RAM 16GB DDR4 | R$ 240,00 |
| 8 | SSD NVMe M.2 1TB | R$ 380,00 |
| 9 | SSD SATA 480GB Kingston | R$ 210,00 |
| 10 | SSD Portátil Externo 1TB | R$ 450,00 |
| 11 | Monitor Gamer 24 Polegadas 144Hz | R$ 890,00 |
| 12 | Monitor Ultrawide 29 Polegadas | R$ 1.150,00 |
| 13 | Xiaomi Redmi Note 13 | R$ 1.250,00 |
| 14 | Xiaomi Poco X6 Pro | R$ 1.950,00 |
| 15 | Xiaomi Redmi 13C | R$ 899,00 |
| 16 | Tablet Xiaomi Pad 6 | R$ 2.100,00 |
| 17 | Tablet Samsung Galaxy Tab S6 Lite | R$ 1.750,00 |
| 18 | Carregador Turbo Xiaomi 67W | R$ 100,00 |
| 19 | Fone Bluetooth Redmi Buds 5 | R$ 180,00 |
| 20 | Cabo HDMI 2.1 Ultra HD | R$ 25,00 |

Fonte: [`produtos.json`](produtos.json). Os preços dos códigos 3 e 18 refletem a atualização realizada pela equipe.

</details>

## 04 / Arquitetura e fluxo

<table>
  <tr><th>Camada</th><th>Responsabilidade</th></tr>
  <tr><td><code>main.py</code></td><td>Interface de terminal, regras de venda, validações e persistência.</td></tr>
  <tr><td><code>produtos.json</code></td><td>Catálogo: código, nome e preço de cada produto.</td></tr>
  <tr><td><code>estoque.json</code></td><td>Saldo disponível por código de produto.</td></tr>
</table>

### Fluxograma do sistema

<p align="center">
  <img src="docs/fluxograma.png" alt="Fluxograma Volt PDV" width="850">
</p>

<sub>Visão geral do fluxo de vendas e estoque. No código atual, uma quantidade inteira inválida retorna à seleção do código do produto; uma resposta inválida à confirmação solicita uma nova resposta. O diagrama resume essas etapas.</sub>

## 05 / Como executar

**Requisitos:** Python 3 instalado e os arquivos `main.py`, `produtos.json` e `estoque.json` na mesma pasta. Não é necessário instalar bibliotecas adicionais.

### VS Code / terminal

Para quem ainda não possui o projeto localmente e tem acesso ao repositório:

```bash
git clone https://github.com/RafaBeckss/projeto-final-mini-pdv.git
cd projeto-final-mini-pdv
```

Se o projeto já estiver no computador, basta abrir a pasta raiz no VS Code. Na versão reorganizada, execute:

```bash
python main.py
```

Em ambientes onde o executável se chama `python3`, utilize `python3 main.py`.

### Demonstração de uma venda

Exemplo com o saldo inicial de demonstração de 10 unidades por produto:

```text
Nome do cliente: Cliente
Digite o número do produto: 1
Estoque disponível: 10 unidades
Digite a quantidade: 3
Estoque restante após reserva: 7 unidades

Produto: Mouse Gamer RGB | Subtotal: R$ 150.00
Deseja adicionar outro produto? (s/n): n

==============================================
 RESUMO DA COMPRA
==============================================
Cliente: Cliente
----------------------------------------------
Total bruto: R$ 150.00
Desconto (10%): R$ 15.00
TOTAL A PAGAR: R$ 135.00
==============================================

Confirmar venda? (s/n): s
Venda confirmada. Estoque atualizado!
Mouse Gamer RGB: Estoque atualizado com sucesso!
Obrigado por comprar na NetByte, Cliente!
```

Após a confirmação, o saldo do produto `1` passa de 10 para 7 no `estoque.json`. O exemplo é ilustrativo; o saldo real depende das vendas anteriores.

### Execução online

A atividade também utiliza o [Online Python](https://www.online-python.com/). Para executar a versão completa, o ambiente online precisa permitir a criação ou o envio dos três arquivos do sistema no mesmo diretório, além da gravação do JSON. Caso o editor não ofereça suporte a arquivos auxiliares ou persistência, utilize o VS Code localmente. Colar apenas o `main.py` não é suficiente.

## 06 / Validação funcional

A validação do sistema considera os cenários obrigatórios da atividade e as regras de negócio da NetByte. A tabela apresenta os resultados esperados para conferência manual.

| ID | Cenário | Resultado esperado |
| :--- | :--- | :--- |
| CT01 | Compra de R$ 50,00 | R$ 50,00, sem desconto |
| CT02 | Compra de R$ 100,00 | R$ 100,00, sem desconto |
| CT03 | Compra de R$ 150,00 | R$ 135,00 |
| CT04 | Compra de R$ 200,00 | R$ 180,00 |
| CT05 | 2 unidades de R$ 30,00 | R$ 60,00 |
| CT06 | 3 unidades de R$ 50,00 | R$ 135,00 |
| CT07 | Produtos de R$ 20,00 e R$ 30,00 | R$ 50,00 |
| CT08 | Responder `n` para não adicionar outro produto | Exibir resumo; agradecer após confirmar |
| CT09 | Compra de R$ 100,01 | R$ 90,01 |

Para reproduzir CT05, CT07 e CT09, utilize uma cópia de demonstração do catálogo com os preços indicados, sem alterar os preços oficiais da loja. A tabela descreve os critérios de aceitação, não um registro de novas execuções.

Também é importante conferir o bloqueio de produtos esgotados, a reserva de quantidades em compras repetidas, a manutenção do saldo em vendas canceladas e a atualização do estoque após a confirmação.

### Troubleshooting / um problema real resolvido

Durante a atualização da branch de estoque, o `git pull` foi bloqueado porque o catálogo local estava modificado e poderia ser sobrescrito pelos commits dos colegas. A comparação com `git diff origin/main -- ApresentacaoNetByte/projeto-final/produtos.json` confirmou que os preços locais já coincidiam com os remotos. Foi restaurado somente o catálogo e, em seguida, o `git pull --ff-only origin main` foi concluído. As alterações de estoque e documentação permaneceram preservadas, sem uso de `stash`. Os caminhos citados correspondem à estrutura anterior à reorganização.

## 07 / Estrutura do repositório

Arquivos principais da entrega:

```text
projeto-final-mini-pdv/
├── README.md
├── main.py
├── produtos.json
├── estoque.json
├── .gitignore
├── docs/
│   ├── requisitos.md
│   ├── fluxograma.png
│   ├── testes.md
│   ├── controle-estoque.md
│   ├── evidencias/
│   │   ├── teste.md.green.jpeg
│   │   └── teste.md.jpeg
│   └── historico/
│       └── Iniciodoprojeto.py
├── assets/
│   ├── logo.png
│   └── banner.png
└── apresentacao/
    └── .gitkeep
```

A reorganização colocou o programa, o catálogo e o estoque na raiz do repositório. O protótipo inicial e as evidências da equipe foram preservados em `docs/`.

| Documentação | Acesso |
| :--- | :--- |
| Requisitos do projeto | [docs/requisitos.md](docs/requisitos.md) |
| Controle de estoque | [docs/controle-estoque.md](docs/controle-estoque.md) |
| Fluxograma do sistema | [docs/fluxograma.png](docs/fluxograma.png) |
| Evidências anteriores | [docs/evidencias/](docs/evidencias/) |
| Protótipo inicial | [docs/historico/Iniciodoprojeto.py](docs/historico/Iniciodoprojeto.py) |

**Materiais a incorporar à entrega:** `assets/demonstracao.png` e `apresentacao/projeto-final.pdf`, caso ainda não tenham sido adicionados pela equipe.

## 08 / Tecnologias e ferramentas

| Tecnologia | Aplicação no projeto |
| :--- | :--- |
| Python | Lógica de programação, entrada e saída, validações e cálculos |
| JSON | Armazenamento do catálogo e persistência do estoque |
| Git | Versionamento, branches e preservação das contribuições |
| GitHub | Colaboração e documentação do repositório |
| Markdown | Documentação técnica do projeto |
| Visual Studio Code | Desenvolvimento e execução local |
| Online Python | Ambiente online indicado na atividade, sujeito ao suporte a arquivos |

## 09 / Unidos da Tech

<table>
  <tr><th align="left">Integrante</th><th align="left">Responsabilidade</th></tr>
  <tr><td><strong>Victor</strong></td><td>Liderança do projeto · Desenvolvimento · Qualidade</td></tr>
  <tr><td><strong>Stefanne</strong></td><td>Desenvolvimento · Qualidade</td></tr>
  <tr><td><strong>Rafaela</strong></td><td>Documentação técnica · Desenvolvimento</td></tr>
  <tr><td><strong>Wanessa</strong></td><td>Design e identidade visual · Desenvolvimento</td></tr>
</table>

**Instrutor:** Leonardo Custodio  
**Formação:** Tech para Todos — Turma 11  
**Instituição:** Escola da Nuvem

O trabalho em equipe reuniu desenvolvimento, qualidade, documentação e design. A evolução do sistema envolveu o uso de branches, atualização de referências remotas, integração de contribuições e validação antes da publicação.

## 10 / Aprendizados e evolução

O projeto permitiu aplicar fundamentos de lógica de programação, estruturas condicionais, laços de repetição, dicionários, manipulação de arquivos, validação de regras de negócio e persistência de dados. A colaboração em equipe também permitiu praticar versionamento, organização do repositório e integração de contribuições.

**Status:** escopo funcional acadêmico concluído na versão local; integração ao repositório remoto e inclusão dos materiais finais ainda a confirmar.

### Próximos passos

- [x] Catálogo digital em JSON e cálculo de vendas.
- [x] Controle de disponibilidade, reserva e baixa de estoque.
- [x] Alertas de estoque baixo e produto esgotado.
- [x] Confirmação e cancelamento com persistência condicionada.
- [x] Reorganização do projeto e documentação técnica.
- [ ] Tratar entradas não inteiras no campo de quantidade.
- [ ] Adicionar cadastro, reposição e histórico de movimentações de estoque.
- [ ] Migrar a persistência para um banco de dados.
- [ ] Desenvolver relatórios de vendas, faturamento e estoque.
- [ ] Integrar meios de pagamento e bandeiras de cartões de crédito.

### Limitações atuais

O Volt PDV é um protótipo acadêmico de terminal, não um emissor de documentos fiscais nem um sistema integrado a pagamentos. A entrada original `int(input())` pode gerar `ValueError` para letras, valores decimais ou campos vazios. O sistema pressupõe JSON válido e operação de um caixa por vez; não oferece controle de concorrência.

---

<div align="center">
  <img src="assets/logo.png" alt="NetByte" width="125">
  <p><strong>NetByte — conectando empresas, pessoas e máquinas.</strong></p>
  <p><sub>VOLT PDV &nbsp; / &nbsp; PROJETO FINAL ACADÊMICO &nbsp; / &nbsp; ESCOLA DA NUVEM</sub></p>
  <p><a href="https://github.com/RafaBeckss/projeto-final-mini-pdv">Repositório do projeto</a></p>
</div>