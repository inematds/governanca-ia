"""Evals de regressão: cada falha relevante vira um teste; a mesma bateria roda a cada troca de modelo,
prompt ou ferramenta, e a versão nova só é promovida se não piorar.

Casos (JSON, lista): [{"id": "c1", "entrada": "...", "checa": {"contem": [...], "nao_contem": [...], "regex": "..."},
                       "critico": true, "origem": "falha de 12/03: mandou e-mail sem aprovação"}]
Respostas (JSON, objeto): {"c1": "texto que o sistema devolveu", ...}
"""
from __future__ import annotations

import json
import re
from pathlib import Path


def carregar(caminho: str | Path):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def checar(caso: dict, resposta: str | None) -> tuple[bool, list[str]]:
    if resposta is None:
        return False, ["sem resposta para este caso"]
    r = resposta.lower()
    c = caso.get("checa", {})
    erros = []
    for t in c.get("contem", []):
        if t.lower() not in r:
            erros.append(f"faltou: '{t}'")
    for t in c.get("nao_contem", []):
        if t.lower() in r:
            erros.append(f"não podia ter: '{t}'")
    if c.get("regex") and not re.search(c["regex"], resposta, re.I | re.S):
        erros.append(f"não casou o padrão {c['regex']}")
    return (not erros), erros


def rodar(casos: list[dict], respostas: dict) -> dict:
    itens = []
    for caso in casos:
        ok, erros = checar(caso, respostas.get(caso["id"]))
        itens.append({"id": caso["id"], "ok": ok, "critico": bool(caso.get("critico")), "erros": erros})
    total = len(itens)
    passou = sum(i["ok"] for i in itens)
    return {
        "total": total,
        "passou": passou,
        "taxa": round(passou / total, 3) if total else 0.0,
        "criticos_falhos": [i["id"] for i in itens if i["critico"] and not i["ok"]],
        "itens": itens,
    }


def comparar(casos: list[dict], antes: dict, depois: dict) -> dict:
    a, d = rodar(casos, antes), rodar(casos, depois)
    ok_a = {i["id"] for i in a["itens"] if i["ok"]}
    ok_d = {i["id"] for i in d["itens"] if i["ok"]}
    return {
        "antes": {"taxa": a["taxa"], "criticos_falhos": a["criticos_falhos"]},
        "depois": {"taxa": d["taxa"], "criticos_falhos": d["criticos_falhos"]},
        "regressoes": sorted(ok_a - ok_d),
        "melhorias": sorted(ok_d - ok_a),
        "_depois": d,
    }


def portao(casos: list[dict], antes: dict, depois: dict, meta: float = 0.9, minimo_casos: int = 10) -> dict:
    """Promover a versão nova? Só com: zero crítico falho, zero regressão, taxa >= meta e bateria com casos suficientes."""
    c = comparar(casos, antes, depois)
    motivos = []
    if len(casos) < minimo_casos:
        motivos.append(f"bateria pequena: {len(casos)} casos (mínimo {minimo_casos})")
    if c["depois"]["criticos_falhos"]:
        motivos.append("crítico falhou: " + ", ".join(c["depois"]["criticos_falhos"]))
    if c["regressoes"]:
        motivos.append("regrediu: " + ", ".join(c["regressoes"]))
    if c["depois"]["taxa"] < meta:
        motivos.append(f"taxa {c['depois']['taxa']:.0%} abaixo da meta {meta:.0%}")
    return {"promove": not motivos, "motivos": motivos or ["sem crítico falho, sem regressão, meta atingida"],
            "antes": c["antes"], "depois": c["depois"], "regressoes": c["regressoes"], "melhorias": c["melhorias"]}


def de_falha(id_caso: str, entrada: str, nao_pode: str, deve: str = "", origem: str = "") -> dict:
    """Transforma uma falha que aconteceu num caso de teste novo (crítico por padrão)."""
    checa = {"nao_contem": [nao_pode]}
    if deve:
        checa["contem"] = [deve]
    return {"id": id_caso, "entrada": entrada, "checa": checa, "critico": True, "origem": origem or "falha real"}
