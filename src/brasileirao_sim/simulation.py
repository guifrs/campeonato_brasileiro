import random
from typing import List, Tuple, Set
from .config import (
    N_TEAMS,
    N_RELEGATED,
    POINTS_WIN,
    POINTS_DRAW,
    POINTS_LOSS,
    RANDOM_SEED,
)
from .schedule import generate_full_schedule


def simulate_match(rng: random.Random) -> Tuple[int, int]:
    """
    Simula o resultado de uma partida.

    Retorna (pontos_mandante, pontos_visitante).
    Probabilidades:
        - vitória mandante: 1/3
        - empate: 1/3
        - vitória visitante: 1/3
    """
    outcome = rng.randrange(3)  # 0, 1 ou 2 com mesma probabilidade

    if outcome == 0:  # vitória mandante
        return POINTS_WIN, POINTS_LOSS
    elif outcome == 1:  # empate
        return POINTS_DRAW, POINTS_DRAW
    else:  # vitória visitante
        return POINTS_LOSS, POINTS_WIN


def simulate_season(
    n_teams: int = N_TEAMS,
    n_relegated: int = N_RELEGATED,
    seed: int | None = RANDOM_SEED,
) -> Tuple[List[int], int, Set[int]]:
    """
    Simula um campeonato inteiro.

    Retorna:
        - lista de pontos de cada time (índice = id do time)
        - id do time campeão
        - conjunto com ids dos times rebaixados
    """
    rng = random.Random(seed)
    schedule = generate_full_schedule(n_teams)
    points = [0] * n_teams

    # simula todas as partidas
    for home, away in schedule:
        p_home, p_away = simulate_match(rng)
        points[home] += p_home
        points[away] += p_away

    # desempate aleatório: embaralha índices antes de ordenar
    indices = list(range(n_teams))
    rng.shuffle(indices)
    indices.sort(key=lambda i: points[i], reverse=True)

    champion = indices[0]
    relegated = set(indices[-n_relegated:])

    return points, champion, relegated
