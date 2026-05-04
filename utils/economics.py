from dataclasses import dataclass


@dataclass(frozen=True)
class CostInputs:
    tickets: int
    tokens_por_ticket: int
    eur_por_1k_tokens: float
    fcr: float  # 0..1
    coste_hora_agente: float
    aht_min: float


def compute_costs(x: CostInputs) -> dict:
    """
    Calcula el coste total del sistema de IA.

    Coste TI: coste directo del uso del modelo por tokens.
    Coste Operativo SI: coste humano generado por tickets que no se resuelven en primer contacto.
    """
    if x.tickets < 0:
        raise ValueError("tickets debe ser >= 0")
    if x.tokens_por_ticket < 0:
        raise ValueError("tokens_por_ticket debe ser >= 0")
    if x.eur_por_1k_tokens < 0:
        raise ValueError("eur_por_1k_tokens debe ser >= 0")
    if not 0 <= x.fcr <= 1:
        raise ValueError("fcr debe estar entre 0 y 1")
    if x.coste_hora_agente < 0:
        raise ValueError("coste_hora_agente debe ser >= 0")
    if x.aht_min < 0:
        raise ValueError("aht_min debe ser >= 0")

    tokens_total = x.tickets * x.tokens_por_ticket
    coste_ti = (tokens_total / 1000.0) * x.eur_por_1k_tokens

    coste_ticket_humano = (x.aht_min / 60.0) * x.coste_hora_agente
    coste_operativo = x.tickets * (1.0 - x.fcr) * coste_ticket_humano

    return {
        "tokens_total": tokens_total,
        "coste_ti": coste_ti,
        "coste_ticket_humano": coste_ticket_humano,
        "coste_operativo": coste_operativo,
        "coste_total": coste_ti + coste_operativo,
    }
