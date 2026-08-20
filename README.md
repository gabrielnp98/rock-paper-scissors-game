# Rock Paper Scissors Game 🪨📄✂️

Jogo de pedra, papel e tesoura em Python, jogado direto no terminal contra o
computador, com placar acumulado ao longo das partidas.

## Como jogar

```bash
python rock_paper_scissors.py
```

- Digite `pedra`, `papel` ou `tesoura` e pressione Enter para jogar uma rodada.
- O computador escolhe aleatoriamente sua jogada.
- O resultado da rodada (vitória, derrota ou empate) é exibido, junto com o
  placar acumulado.
- Digite `q` a qualquer momento para encerrar o jogo e ver o placar final.

## Exemplo de execução

```
Escreva pedra/papel/tesoura ou q para parar o jogo: pedra
O computador escolheu tesoura.
Você ganhou!

Escreva pedra/papel/tesoura ou q para parar o jogo: papel
O computador escolheu papel.
Empatou

Escreva pedra/papel/tesoura ou q para parar o jogo: q
Você ganhou 1 vezes.
O computador ganhou 0 vezes.
Fim de jogo!
```

## Como funciona

- O jogo roda em um loop contínuo (`while True`), pedindo uma jogada a cada
  rodada, até o usuário digitar `q`.
- Entradas inválidas (qualquer coisa fora de `pedra`, `papel`, `tesoura` ou
  `q`) são simplesmente ignoradas, e uma nova rodada é solicitada.
- A jogada do computador é sorteada com `random.randint(0, 2)`, mapeada para
  uma lista de opções (`0 = pedra`, `1 = papel`, `2 = tesoura`).
- O resultado de cada rodada é decidido comparando a jogada do usuário com a
  do computador, seguindo as regras clássicas do jogo.
- Vitórias do usuário e do computador são somadas em contadores (`user_wins`,
  `computer_wins`), exibidos ao final da execução.

## Estrutura do projeto

```
rock-paper-scissors-game/
├── rock_paper_scissors.py
└── README.md
```

## Stack

Python 3 (biblioteca padrão apenas — sem dependências externas).

## Possíveis evoluções

- Validar a entrada avisando o usuário quando ela for inválida, em vez de
  apenas ignorar silenciosamente.
- Adicionar opções extras (ex: pedra-papel-tesoura-lagarto-Spock).
- Registrar o histórico de partidas em um arquivo.
- Adicionar testes automatizados para a lógica de decisão de vitória/derrota.
