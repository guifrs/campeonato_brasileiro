from collections import defaultdict
from typing import Dict, Tuple, List
from .config import N_TEAMS
from .simulation import simulate_season


def run_many_seasons(
    n_seasons: int,
    n_teams: int = N_TEAMS,
    base_seed: int = 0,
) -> Tuple[
    Dict[int, int],
    Dict[int, int],
    Dict[int, int],
]:
    """
    Roda várias simulações de campeonato.

    Retorna três dicionários indexados por número de pontos:
        - total_por_pontos[pts] = quantas vezes apareceu um time com pts
        - campeao_por_pontos[pts] = quantas vezes esse time foi campeão
        - rebaixado_por_pontos[pts] = quantas vezes esse time foi rebaixado
    """
    total_por_pontos = defaultdict(int)
    campeao_por_pontos = defaultdict(int)
    rebaixado_por_pontos = defaultdict(int)

    for season_idx in range(n_seasons):
        # muda a seed a cada temporada pra não repetir exatamente o mesmo campeonato
        seed = base_seed + season_idx
        points, champion, relegated = simulate_season(
            n_teams=n_teams,
            seed=seed,
        )

        for team_id, pts in enumerate(points):
            total_por_pontos[pts] += 1
            if team_id == champion:
                campeao_por_pontos[pts] += 1
            if team_id in relegated:
                rebaixado_por_pontos[pts] += 1

    return total_por_pontos, campeao_por_pontos, rebaixado_por_pontos


def compute_probabilities(
    total_por_pontos,
    campeao_por_pontos,
    rebaixado_por_pontos,
) -> List[dict]:
    """
    Converte contagens em probabilidades.

    Retorna uma lista de dicts com:
        {
            "pontos": X,
            "vezes_observado": N,
            "p_campeao": ...,
            "p_rebaixado": ...
        }
    """
    rows = []
    for pts in sorted(total_por_pontos.keys()):
        total = total_por_pontos[pts]
        p_champ = campeao_por_pontos[pts] / total
        p_releg = rebaixado_por_pontos[pts] / total
        rows.append(
            {
                "pontos": pts,
                "vezes_observado": total,
                "p_campeao": p_champ,
                "p_rebaixado": p_releg,
            }
        )
    return rows


def probability_relegated_with_points(
    rows: List[dict],
    target_points: int,
) -> float | None:
    """
    Dado o resultado de compute_probabilities, devolve especificamente
    a probabilidade de rebaixamento com X pontos.
    """
    for row in rows:
        if row["pontos"] == target_points:
            return row["p_rebaixado"]
    return None
