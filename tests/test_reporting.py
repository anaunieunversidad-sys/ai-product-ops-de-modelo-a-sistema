from utils.reporting import generate_sdd_markdown, markdown_to_pdf_bytes


def sample_state():
    return {
        "sdd_goal": "Diseñar un sistema IA gobernable.",
        "pipeline_ordered": ["Auth", "Filtro PII", "RAG", "Inferencia", "Validación Humana", "Auditoría"],
        "roles": {
            "kill_switch_owner": "SRE",
            "data_policy_owner": "Legal",
            "service_owner": "Service Owner",
            "sre_owner": "SRE Owner",
            "data_steward": "Data Steward",
        },
        "metrics": {
            "outcome": "FCR",
            "efficiency": "€/ticket",
            "safety": "Fuga PII",
        },
        "guardrails": {"slo_latencia_s": 2.0, "max_halluc_rate": 0.02},
        "sim": {
            "preset": "Pro",
            "tickets": 1000,
            "tokens_por_ticket": 800,
            "eur_por_1k_tokens": 0.80,
            "fcr": 0.72,
            "coste_ti": 640.0,
            "coste_operativo": 1750.0,
            "coste_total": 2390.0,
        },
    }


def test_generate_sdd_markdown_contains_sections():
    md = generate_sdd_markdown(sample_state())
    assert "AI Product Ops" in md
    assert "Trade-offs TI vs SI" in md
    assert "Kill Switch definido" in md
    assert "FCR" in md


def test_markdown_to_pdf_bytes_not_empty():
    md = generate_sdd_markdown(sample_state())
    pdf = markdown_to_pdf_bytes(md)
    assert isinstance(pdf, bytes)
    assert len(pdf) > 1000
    assert pdf.startswith(b"%PDF")
