"""Mensuração de valor: linha de base ANTES da automação e medições aos 30, 60 e 90 dias.

Entrada (JSON):
{"base": {"horas_por_tarefa": 0.5, "tarefas_mes": 400, "custo_hora": 60, "taxa_erro": 0.08},
 "medicoes": [{"dia": 30, "horas_humanas_por_tarefa": 0.2, "tarefas_total": 410, "tarefas_aceitas": 380,
               "taxa_erro": 0.05, "custo_automacao_mes": 2500, "receita_incremental": 0}, ...]}
Moeda: a que você usar; o kit só faz a conta.
"""
from __future__ import annotations


def calcular(dados: dict) -> dict:
    b = dados["base"]
    custo_base_tarefa = b["horas_por_tarefa"] * b["custo_hora"]
    saida = {"custo_por_tarefa_antes": round(custo_base_tarefa, 2), "pontos": []}
    for m in sorted(dados.get("medicoes", []), key=lambda x: x["dia"]):
        aceitas = m["tarefas_aceitas"]
        horas_economizadas = (b["horas_por_tarefa"] - m["horas_humanas_por_tarefa"]) * aceitas
        custo_humano = m["horas_humanas_por_tarefa"] * m["tarefas_total"] * b["custo_hora"]
        custo_total = custo_humano + m["custo_automacao_mes"]
        ganho = horas_economizadas * b["custo_hora"] + m.get("receita_incremental", 0)
        roi = (ganho - m["custo_automacao_mes"]) / m["custo_automacao_mes"] if m["custo_automacao_mes"] else None
        saida["pontos"].append({
            "dia": m["dia"],
            "horas_economizadas": round(horas_economizadas, 1),
            "custo_por_tarefa_aceita": round(custo_total / aceitas, 2) if aceitas else None,
            "taxa_aceite": round(aceitas / m["tarefas_total"], 3) if m["tarefas_total"] else 0,
            "reducao_erros_pp": round((b["taxa_erro"] - m["taxa_erro"]) * 100, 1),
            "receita_incremental": m.get("receita_incremental", 0),
            "custo_automacao": m["custo_automacao_mes"],
            "ganho_liquido": round(ganho - m["custo_automacao_mes"], 2),
            "roi": round(roi, 2) if roi is not None else None,
        })
    alertas = []
    if not saida["pontos"]:
        alertas.append("sem medições: só a linha de base")
    for p in saida["pontos"]:
        if p["roi"] is not None and p["roi"] < 0:
            alertas.append(f"dia {p['dia']}: a automação custa mais do que devolve")
        if p["taxa_aceite"] < 0.8:
            alertas.append(f"dia {p['dia']}: só {p['taxa_aceite']:.0%} das entregas foram aceitas")
    saida["alertas"] = alertas
    return saida


def fmt_moeda(v: float, lingua: str = "pt") -> str:
    s = f"{v:,.2f}"
    if lingua in ("pt", "es"):
        s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return s
