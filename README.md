# Simulador do Campeonato Brasileiro

Simulador estatístico do Campeonato Brasileiro de pontos corridos baseado em Monte Carlo. Estima probabilidades de rebaixamento, título e distribuição de pontos finais.

## Modelo

O simulador utiliza as seguintes simplificações:

- **20 times** jogando **38 partidas** cada (turno e returno)
- **3 resultados equiprováveis** por partida: vitória mandante, empate, vitória visitante
- **Pontuação**: vitória = 3, empate = 1, derrota = 0
- **Desempate**: sorteio aleatório (sem critério de saldo de gols)

Modelo propositalmente simplificado para focar em probabilidade e simulação Monte Carlo, sem pretensão de reproduzir fielmente o campeonato real.

## Instalação

### Pré-requisitos
- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

### Setup

```bash
git clone https://github.com/guifrs/campeonato_brasileiro.git
cd campeonato_brasileiro
uv sync
```

## Uso

```bash
uv run scripts/run_simulation.py --seasons 50000 --points 45
```

### Parâmetros

| Parâmetro | Descrição | Padrão |
|-----------|-----------|--------|
| `--seasons` | Número de temporadas a simular | 50000 |
| `--points` | Pontuação para calcular probabilidades | 45 |

### Resultados Obtidos com seasons = 1_000_000

```
Pontos | #Vezes | P(Campeão) | P(Rebaixado)
-------------------------------------------
    13 |          1 | 0.0000    | 1.0000
    15 |          4 | 0.0000    | 1.0000
    16 |          8 | 0.0000    | 1.0000
    17 |         10 | 0.0000    | 1.0000
    18 |         26 | 0.0000    | 1.0000
    19 |         65 | 0.0000    | 1.0000
    20 |        123 | 0.0000    | 1.0000
    21 |        226 | 0.0000    | 1.0000
    22 |        452 | 0.0000    | 1.0000
    23 |        805 | 0.0000    | 1.0000
    24 |       1429 | 0.0000    | 1.0000
    25 |       2494 | 0.0000    | 1.0000
    26 |       4025 | 0.0000    | 1.0000
    27 |       6606 | 0.0000    | 1.0000
    28 |      10484 | 0.0000    | 1.0000
    29 |      15788 | 0.0000    | 1.0000
    30 |      23914 | 0.0000    | 1.0000
    31 |      34821 | 0.0000    | 1.0000
    32 |      49879 | 0.0000    | 1.0000
    33 |      69552 | 0.0000    | 1.0000
    34 |      95520 | 0.0000    | 1.0000
    35 |     127983 | 0.0000    | 1.0000
    36 |     167716 | 0.0000    | 0.9999
    37 |     215432 | 0.0000    | 0.9996
    38 |     271190 | 0.0000    | 0.9984
    39 |     335157 | 0.0000    | 0.9939
    40 |     406078 | 0.0000    | 0.9805
    41 |     483889 | 0.0000    | 0.9442
    42 |     565566 | 0.0000    | 0.8637
    43 |     646333 | 0.0000    | 0.7193
    44 |     727720 | 0.0000    | 0.5147
    45 |     805930 | 0.0000    | 0.2949
    46 |     876429 | 0.0000    | 0.1240
    47 |     935885 | 0.0000    | 0.0350
    48 |     982457 | 0.0000    | 0.0063
    49 |    1015899 | 0.0000    | 0.0006
    50 |    1030629 | 0.0000    | 0.0000
    51 |    1031481 | 0.0000    | 0.0000
    52 |    1011928 | 0.0000    | 0.0000
    53 |     977493 | 0.0000    | 0.0000
    54 |     930118 | 0.0000    | 0.0000
    55 |     869960 | 0.0001    | 0.0000
    56 |     801189 | 0.0006    | 0.0000
    57 |     725050 | 0.0035    | 0.0000
    58 |     645090 | 0.0129    | 0.0000
    59 |     568381 | 0.0369    | 0.0000
    60 |     491146 | 0.0825    | 0.0000
    61 |     417026 | 0.1526    | 0.0000
    62 |     349607 | 0.2464    | 0.0000
    63 |     287044 | 0.3536    | 0.0000
    64 |     232258 | 0.4687    | 0.0000
    65 |     185048 | 0.5762    | 0.0000
    66 |     145902 | 0.6722    | 0.0000
    67 |     112751 | 0.7572    | 0.0000
    68 |      85535 | 0.8244    | 0.0000
    69 |      64241 | 0.8744    | 0.0000
    70 |      47325 | 0.9121    | 0.0000
    71 |      34549 | 0.9404    | 0.0000
    72 |      24330 | 0.9586    | 0.0000
    73 |      17382 | 0.9720    | 0.0000
    74 |      11708 | 0.9852    | 0.0000
    75 |       8089 | 0.9904    | 0.0000
    76 |       5377 | 0.9959    | 0.0000
    77 |       3483 | 0.9968    | 0.0000
    78 |       2261 | 0.9991    | 0.0000
    79 |       1444 | 0.9993    | 0.0000
    80 |        941 | 1.0000    | 0.0000
    81 |        537 | 0.9981    | 0.0000
    82 |        326 | 1.0000    | 0.0000
    83 |        221 | 1.0000    | 0.0000
    84 |        120 | 1.0000    | 0.0000
    85 |         54 | 1.0000    | 0.0000
    86 |         35 | 1.0000    | 0.0000
    87 |         23 | 1.0000    | 0.0000
    88 |         12 | 1.0000    | 0.0000
    89 |          6 | 1.0000    | 0.0000
    90 |          1 | 1.0000    | 0.0000
    91 |          1 | 1.0000    | 0.0000
    92 |          2 | 1.0000    | 0.0000

Probabilidade de ser rebaixado com 45 pontos: 29.4920%
```

## Estrutura

```
src/brasileirao_sim/
├── config.py       # Constantes e configurações
├── schedule.py     # Gerador de calendário
├── simulation.py   # Motor de simulação
└── stats.py        # Análise estatística
```

## Notas

- **Performance**: ~67K simulações/segundo em Python puro
- **Precisão**: Aumente `--seasons` para reduzir variância
  - 10K: indicativo
  - 50K: bom para análise
  - 200K+: convergência estável

## Extensões Planejadas

- Otimizar com NumPy ou Numba
- Adicionar visualizações com matplotlib
- Modelar vantagem de mando de campo
- Introduzir ratings distintos entre times
- Simular gols com distribuições Poisson

## Licença

MIT