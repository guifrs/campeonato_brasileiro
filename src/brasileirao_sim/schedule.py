from typing import List, Tuple
from .config import N_TEAMS

Match = Tuple[int, int]  # (mandante, visitante)


def generate_full_schedule(n_teams: int = N_TEAMS) -> List[Match]:
    """
    Gera a lista de partidas de um campeonato de pontos corridos
    com turno e returno.

    Retorna uma lista de tuplas (mandante, visitante), onde cada time
    é representado por um inteiro de 0 a n_teams-1.
    """
    matches: List[Match] = []
    for home in range(n_teams):
        for away in range(n_teams):
            if home == away:
                continue
            matches.append((home, away))
    return matches
