import sys
from pathlib import Path

# Add parent directory to path so we can import src module
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.brasileirao_sim.stats import (
    run_many_seasons,
    compute_probabilities,
    probability_relegated_with_points,
)


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Simulador simples do Brasileirão para estimar probabilidades por pontuação."
    )
    parser.add_argument(
        "--seasons",
        type=int,
        default=50000,
        help="Número de campeonatos simulados (quanto mais, mais preciso, mas mais demorado).",
    )
    parser.add_argument(
        "--points",
        type=int,
        default=45,
        help="Número de pontos para calcular P(rebaixado | pontos).",
    )

    args = parser.parse_args()

    total, champ, releg = run_many_seasons(args.seasons)
    rows = compute_probabilities(total, champ, releg)

    print("Pontos | #Vezes | P(Campeão) | P(Rebaixado)")
    print("-------------------------------------------")
    for row in rows:
        print(
            f"{row['pontos']:>6} | {row['vezes_observado']:>10} | "
            f"{row['p_campeao']:.4f}    | {row['p_rebaixado']:.4f}"
        )

    prob_45 = probability_relegated_with_points(rows, args.points)
    if prob_45 is not None:
        print()
        print(f"Probabilidade de ser rebaixado com {args.points} pontos: {prob_45:.4%}")
    else:
        print()
        print(
            f"Nenhum time terminou exatamente com {args.points} pontos nas simulações."
        )


if __name__ == "__main__":
    main()
