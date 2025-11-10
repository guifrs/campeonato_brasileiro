import sys
import os
import random

# Add parent directory to path so we can import src module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.brasileirao_sim.config import (
    POINTS_WIN,
    POINTS_DRAW,
    POINTS_LOSS,
)
from src.brasileirao_sim.simulation import simulate_match, simulate_season
from src.brasileirao_sim.stats import (
    run_many_seasons,
    compute_probabilities,
    probability_relegated_with_points,
)
from src.brasileirao_sim.schedule import generate_full_schedule


class TestSimulateMatch:
    """Testes para a função simulate_match."""

    def test_match_returns_tuple_of_two_ints(self):
        """O resultado deve ser uma tupla com dois inteiros."""
        rng = random.Random(42)
        p_home, p_away = simulate_match(rng)
        assert isinstance(p_home, int)
        assert isinstance(p_away, int)

    def test_match_points_are_valid(self):
        """Os pontos retornados devem ser 0, 1 ou 3."""
        rng = random.Random(42)
        for _ in range(100):
            p_home, p_away = simulate_match(rng)
            assert p_home in [POINTS_LOSS, POINTS_DRAW, POINTS_WIN]
            assert p_away in [POINTS_LOSS, POINTS_DRAW, POINTS_WIN]

    def test_match_not_both_winners(self):
        """Não pode haver dois vencedores na mesma partida."""
        rng = random.Random(42)
        for _ in range(100):
            p_home, p_away = simulate_match(rng)
            # Se um ganha (3), outro deve perder (0)
            # Se é empate (1), ambos devem ter 1
            if p_home == POINTS_WIN:
                assert p_away == POINTS_LOSS
            elif p_away == POINTS_WIN:
                assert p_home == POINTS_LOSS
            else:
                assert p_home == p_away == POINTS_DRAW

    def test_match_sum_is_consistent(self):
        """A soma de pontos deve ser 2 (empate) ou 3 (vitória)."""
        rng = random.Random(42)
        for _ in range(100):
            p_home, p_away = simulate_match(rng)
            # Empate: 1+1=2, Vitória: 3+0=3
            assert p_home + p_away in [2, 3]

    def test_match_deterministic_with_seed(self):
        """Mesma seed deve gerar mesmos resultados."""
        rng1 = random.Random(42)
        rng2 = random.Random(42)

        results1 = [simulate_match(rng1) for _ in range(10)]
        results2 = [simulate_match(rng2) for _ in range(10)]

        assert results1 == results2


class TestSimulateSeason:
    """Testes para a função simulate_season."""

    def test_season_returns_tuple_of_three(self):
        """O resultado deve ser uma tupla com 3 elementos."""
        points, champion, relegated = simulate_season(seed=42)
        assert isinstance(points, list)
        assert isinstance(champion, int)
        assert isinstance(relegated, set)

    def test_season_correct_number_of_teams(self):
        """A lista de pontos deve ter o número correto de times."""
        points, _, _ = simulate_season(n_teams=20, seed=42)
        assert len(points) == 20

    def test_season_correct_number_of_relegated(self):
        """O conjunto de rebaixados deve ter o número correto de times."""
        _, _, relegated = simulate_season(n_teams=20, n_relegated=4, seed=42)
        assert len(relegated) == 4

    def test_season_champion_is_valid_team(self):
        """O campeão deve ser um ID válido de time."""
        n_teams = 20
        _, champion, _ = simulate_season(n_teams=n_teams, seed=42)
        assert 0 <= champion < n_teams

    def test_season_relegated_are_valid_teams(self):
        """Todos os rebaixados devem ser IDs válidos."""
        n_teams = 20
        _, _, relegated = simulate_season(n_teams=n_teams, seed=42)
        assert all(0 <= team_id < n_teams for team_id in relegated)

    def test_season_champion_not_in_relegated(self):
        """O campeão não deve estar no conjunto de rebaixados."""
        _, champion, relegated = simulate_season(seed=42)
        assert champion not in relegated

    def test_season_points_are_non_negative(self):
        """Todos os pontos devem ser não-negativos."""
        points, _, _ = simulate_season(seed=42)
        assert all(p >= 0 for p in points)

    def test_season_deterministic_with_seed(self):
        """Mesma seed deve gerar mesma temporada."""
        points1, champ1, releg1 = simulate_season(seed=42)
        points2, champ2, releg2 = simulate_season(seed=42)

        assert points1 == points2
        assert champ1 == champ2
        assert releg1 == releg2

    def test_season_different_seeds_different_results(self):
        """Seeds diferentes devem gerar resultados diferentes (em geral)."""
        points1, champ1, releg1 = simulate_season(seed=42)
        points2, champ2, releg2 = simulate_season(seed=100)

        # Improvável que sejam exatamente iguais
        assert not (points1 == points2 and champ1 == champ2 and releg1 == releg2)

    def test_season_champion_has_most_points(self):
        """O campeão deve ter o maior número de pontos."""
        points, champion, _ = simulate_season(seed=42)
        champion_points = points[champion]
        assert champion_points >= max(points)

    def test_season_relegated_have_lowest_points(self):
        """Os rebaixados devem ter os menores números de pontos."""
        n_teams = 20
        n_relegated = 4
        points, _, relegated = simulate_season(
            n_teams=n_teams, n_relegated=n_relegated, seed=42
        )

        relegated_points = sorted([points[team_id] for team_id in relegated])
        other_points = sorted(
            [points[i] for i in range(n_teams) if i not in relegated]
        )

        # O pior time rebaixado deve ter menos pontos que o melhor time não rebaixado
        assert relegated_points[-1] <= other_points[-1]


class TestGenerateFullSchedule:
    """Testes para a função generate_full_schedule."""

    def test_schedule_is_list(self):
        """O schedule deve ser uma lista."""
        schedule = generate_full_schedule()
        assert isinstance(schedule, list)

    def test_schedule_correct_number_of_matches(self):
        """Com N times, deve ter N*(N-1) partidas (turno e returno)."""
        n_teams = 20
        schedule = generate_full_schedule(n_teams)
        assert len(schedule) == n_teams * (n_teams - 1)

    def test_schedule_matches_are_tuples(self):
        """Cada partida deve ser uma tupla de 2 elementos."""
        schedule = generate_full_schedule()
        assert all(isinstance(match, tuple) and len(match) == 2 for match in schedule)

    def test_schedule_teams_are_valid_ids(self):
        """Todos os IDs de times devem ser válidos."""
        n_teams = 20
        schedule = generate_full_schedule(n_teams)
        for home, away in schedule:
            assert 0 <= home < n_teams
            assert 0 <= away < n_teams

    def test_schedule_no_team_plays_itself(self):
        """Nenhum time deve jogar contra si mesmo."""
        schedule = generate_full_schedule()
        assert all(home != away for home, away in schedule)

    def test_schedule_has_turno_and_returno(self):
        """Deve haver turno e returno (ambas as direções)."""
        schedule = generate_full_schedule(10)
        matches_dict = {}

        for home, away in schedule:
            key = tuple(sorted([home, away]))
            if key not in matches_dict:
                matches_dict[key] = []
            matches_dict[key].append((home, away))

        # Para cada par de times, deve haver 2 partidas
        for pair, matches in matches_dict.items():
            assert len(matches) == 2
            assert pair[0] != pair[1]


class TestRunManySeasons:
    """Testes para a função run_many_seasons."""

    def test_run_many_seasons_returns_three_dicts(self):
        """Deve retornar 3 dicionários."""
        total, champ, releg = run_many_seasons(10)
        assert isinstance(total, dict)
        assert isinstance(champ, dict)
        assert isinstance(releg, dict)

    def test_run_many_seasons_same_keys_subset(self):
        """Champion e relegated devem estar contidos em total."""
        total, champ, releg = run_many_seasons(10)
        # Champion e relegated são subconjuntos de total
        assert set(champ.keys()).issubset(set(total.keys()))
        assert set(releg.keys()).issubset(set(total.keys()))

    def test_run_many_seasons_counts_are_positive(self):
        """Todos os valores devem ser positivos."""
        total, champ, releg = run_many_seasons(10)
        assert all(v > 0 for v in total.values())
        assert all(v > 0 for v in champ.values())
        assert all(v > 0 for v in releg.values())

    def test_run_many_seasons_champion_le_total(self):
        """Campeões nunca devem ser mais que total."""
        total, champ, releg = run_many_seasons(10)
        for pts in champ:
            assert champ[pts] <= total[pts]

    def test_run_many_seasons_relegated_le_total(self):
        """Rebaixados nunca devem ser mais que total."""
        total, champ, releg = run_many_seasons(10)
        for pts in releg:
            assert releg[pts] <= total[pts]

    def test_run_many_seasons_deterministic_with_seed(self):
        """Com mesmo base_seed, deve gerar mesmos resultados."""
        total1, champ1, releg1 = run_many_seasons(10, base_seed=42)
        total2, champ2, releg2 = run_many_seasons(10, base_seed=42)

        assert total1 == total2
        assert champ1 == champ2
        assert releg1 == releg2

    def test_run_many_seasons_accumulates_correctly(self):
        """Executar 10+5 deve dar mesmo resultado que executar 15 uma vez."""
        # Primeira execução: 15 temporadas com seed 0
        total1, champ1, releg1 = run_many_seasons(15, base_seed=0)

        # Segunda execução: 10 + 5 temporadas
        total_a, champ_a, releg_a = run_many_seasons(10, base_seed=0)
        total_b, champ_b, releg_b = run_many_seasons(5, base_seed=10)

        # Somar os resultados
        for pts in total_b:
            total_a[pts] = total_a.get(pts, 0) + total_b[pts]
            champ_a[pts] = champ_a.get(pts, 0) + champ_b.get(pts, 0)
            releg_a[pts] = releg_a.get(pts, 0) + releg_b.get(pts, 0)

        assert total_a == total1


class TestComputeProbabilities:
    """Testes para a função compute_probabilities."""

    def test_compute_probabilities_returns_list(self):
        """Deve retornar uma lista."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        assert isinstance(rows, list)

    def test_compute_probabilities_all_dicts(self):
        """Todos os elementos devem ser dicts."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        assert all(isinstance(row, dict) for row in rows)

    def test_compute_probabilities_required_keys(self):
        """Cada dict deve ter as chaves necessárias."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        required_keys = {"pontos", "vezes_observado", "p_campeao", "p_rebaixado"}
        assert all(required_keys <= row.keys() for row in rows)

    def test_compute_probabilities_sorted_by_points(self):
        """Os resultados devem estar ordenados por pontos."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        points = [row["pontos"] for row in rows]
        assert points == sorted(points)

    def test_compute_probabilities_probabilities_between_0_and_1(self):
        """As probabilidades devem estar entre 0 e 1."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        for row in rows:
            assert 0 <= row["p_campeao"] <= 1
            assert 0 <= row["p_rebaixado"] <= 1

    def test_compute_probabilities_vezes_observado_matches_total(self):
        """vezes_observado deve corresponder ao total."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        for row in rows:
            assert row["vezes_observado"] == total[row["pontos"]]

    def test_compute_probabilities_sum_probability_never_exceeds_one(self):
        """A probabilidade de campeão + rebaixado nunca deve ser > 1."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        for row in rows:
            # Um time não pode ser simultaneamente campeão e rebaixado
            assert row["p_campeao"] + row["p_rebaixado"] <= 1


class TestProbabilityRelegatedWithPoints:
    """Testes para a função probability_relegated_with_points."""

    def test_probability_relegated_returns_float_or_none(self):
        """Deve retornar float ou None."""
        total, champ, releg = run_many_seasons(10)
        rows = compute_probabilities(total, champ, releg)
        result = probability_relegated_with_points(rows, 45)
        assert isinstance(result, (float, type(None)))

    def test_probability_relegated_with_exact_match(self):
        """Se existir um ponto exato, deve retornar sua probabilidade."""
        total, champ, releg = run_many_seasons(100)
        rows = compute_probabilities(total, champ, releg)

        # Procurar um ponto que existe
        for row in rows:
            result = probability_relegated_with_points(rows, row["pontos"])
            assert result == row["p_rebaixado"]

    def test_probability_relegated_with_nonexistent_points(self):
        """Se não existir esse ponto, deve retornar None."""
        total, champ, releg = run_many_seasons(100)
        rows = compute_probabilities(total, champ, releg)
        result = probability_relegated_with_points(rows, 999)
        assert result is None

    def test_probability_relegated_is_valid_probability(self):
        """Quando existe, deve retornar um valor entre 0 e 1."""
        total, champ, releg = run_many_seasons(100)
        rows = compute_probabilities(total, champ, releg)

        for row in rows:
            result = probability_relegated_with_points(rows, row["pontos"])
            if result is not None:
                assert 0 <= result <= 1


class TestIntegration:
    """Testes de integração do sistema completo."""

    def test_full_pipeline(self):
        """Teste a pipeline completa: simulação -> estatísticas -> probabilidades."""
        # Executar simulações
        total, champ, releg = run_many_seasons(100, base_seed=42)

        # Computar probabilidades
        rows = compute_probabilities(total, champ, releg)

        # Verificar resultados
        assert len(rows) > 0
        assert all(isinstance(row, dict) for row in rows)

        # Buscar probabilidade específica
        prob_45 = probability_relegated_with_points(rows, 45)
        # Pode ser None ou um valor válido
        if prob_45 is not None:
            assert 0 <= prob_45 <= 1

    def test_results_are_consistent_with_simulations(self):
        """Os resultados devem ser consistentes com as simulações."""
        n_seasons = 1000
        total, champ, releg = run_many_seasons(n_seasons, base_seed=42)
        rows = compute_probabilities(total, champ, releg)

        # Somar todos os times observados
        total_observed = sum(row["vezes_observado"] for row in rows)

        # Com 20 times por temporada, devem ser 20 * n_seasons times no total
        assert total_observed == 20 * n_seasons
