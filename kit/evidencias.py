"""Livro de evidências: o que foi pedido, o requisito, o critério de aceitação, o que foi executado, validado e entregue.

Cada linha (JSONL) carrega o hash da anterior: apagar ou editar uma linha quebra a corrente e o `conferir` acusa.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ETAPAS = ["pedido", "requisito", "criterio", "execucao", "validacao", "entrega"]


def _hash(registro: dict) -> str:
    base = {k: v for k, v in registro.items() if k != "hash"}
    return hashlib.sha256(json.dumps(base, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def ler(caminho: str | Path) -> list[dict]:
    p = Path(caminho)
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def adicionar(caminho: str | Path, etapa: str, ref: str, texto: str, quem: str, quando: str | None = None) -> dict:
    if etapa not in ETAPAS:
        raise ValueError(f"etapa deve ser uma de: {', '.join(ETAPAS)}")
    linhas = ler(caminho)
    reg = {
        "seq": len(linhas) + 1,
        "etapa": etapa,
        "ref": ref,
        "texto": texto,
        "quem": quem,
        "quando": quando or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "anterior": linhas[-1]["hash"] if linhas else "0" * 64,
    }
    reg["hash"] = _hash(reg)
    with Path(caminho).open("a", encoding="utf-8") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")
    return reg


def conferir(caminho: str | Path) -> dict:
    linhas = ler(caminho)
    problemas = []
    anterior = "0" * 64
    for i, r in enumerate(linhas, 1):
        if r.get("seq") != i:
            problemas.append(f"linha {i}: sequência {r.get('seq')} fora de ordem (linha apagada ou inserida?)")
        if r.get("anterior") != anterior:
            problemas.append(f"linha {i}: corrente quebrada (a linha anterior mudou ou sumiu)")
        if _hash(r) != r.get("hash"):
            problemas.append(f"linha {i}: conteúdo editado depois de gravado")
        anterior = r.get("hash", "")
    por_ref: dict[str, list[str]] = {}
    for r in linhas:
        por_ref.setdefault(r["ref"], []).append(r["etapa"])
    tarefas = {}
    for ref, etapas in por_ref.items():
        faltam = [e for e in ETAPAS if e not in etapas]
        alertas = []
        if "entrega" in etapas and "validacao" not in etapas:
            alertas.append("entregue sem validação")
        if "execucao" in etapas and "criterio" not in etapas:
            alertas.append("executado sem critério de aceitação")
        if "entrega" in etapas and "validacao" in etapas and etapas.index("entrega") < etapas.index("validacao"):
            alertas.append("entregue antes de validar")
        tarefas[ref] = {"completa": not faltam and not alertas, "faltam": faltam, "alertas": alertas}
    return {"linhas": len(linhas), "integra": not problemas, "problemas": problemas, "tarefas": tarefas}
