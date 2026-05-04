import pytest
from utils.economics import CostInputs, compute_costs


def test_compute_costs_pro_example():
    x = CostInputs(
        tickets=1000,
        tokens_por_ticket=800,
        eur_por_1k_tokens=0.80,
        fcr=0.72,
        coste_hora_agente=25.0,
        aht_min=15.0,
    )
    r = compute_costs(x)
    assert r["tokens_total"] == 800000
    assert r["coste_ti"] == pytest.approx(640.0)
    assert r["coste_ticket_humano"] == pytest.approx(6.25)
    assert r["coste_operativo"] == pytest.approx(1750.0)
    assert r["coste_total"] == pytest.approx(2390.0)


def test_compute_costs_rejects_invalid_fcr():
    with pytest.raises(ValueError):
        compute_costs(
            CostInputs(
                tickets=100,
                tokens_por_ticket=500,
                eur_por_1k_tokens=0.2,
                fcr=1.2,
                coste_hora_agente=20,
                aht_min=10,
            )
        )
