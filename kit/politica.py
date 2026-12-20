"""Ficha de política de cada agente: dono, nível de autonomia, teto de risco, ferramentas, credencial, registro,
botão de desligar, aprovador e evals. O conferidor dá nota 0–10 e aponta o que falta.

Modelo: modelos/politica-agente.json
"""
from __future__ import annotations

from .risco import RISCOS

DONOS_RUINS = {"ti", "t.i.", "it", "suporte", "fornecedor", "vendor", "", "ninguém", "ninguem", "?"}


def _r(v) -> int:
    return int(str(v).upper().lstrip("R"))


def conferir(p: dict) -> dict:
    erros, avisos, pontos = [], [], 0

    dono = str(p.get("dono", "")).strip()
    if dono.lower() in DONOS_RUINS:
        erros.append("sem dono do negócio (TI ou fornecedor não é dono: quem responde pelo resultado?)")
    else:
        pontos += 1

    al = p.get("nivel_al")
    if not isinstance(al, int) or not 1 <= al <= 6:
        erros.append("nivel_al ausente ou fora de 1–6")
    else:
        pontos += 1

    teto = p.get("teto_risco")
    if str(teto).upper() not in RISCOS:
        erros.append("teto_risco ausente (R1–R5): até onde ele pode ir sozinho?")
        teto_n = 0
    else:
        teto_n = _r(teto)
        pontos += 1

    ferramentas = p.get("ferramentas", [])
    if not ferramentas:
        erros.append("nenhuma ferramenta listada: o que ele pode chamar?")
    else:
        pontos += 1
        acima = [f["nome"] for f in ferramentas if teto_n and _r(f.get("risco", "R5")) > teto_n and not f.get("pede_aprovacao")]
        if acima:
            erros.append("ferramentas acima do teto sem pedir aprovação: " + ", ".join(acima))
        else:
            pontos += 1
        r5 = [f["nome"] for f in ferramentas if _r(f.get("risco", "R5")) == 5]
        if r5 and not p.get("aprovador_r5"):
            erros.append("há ferramenta R5 (" + ", ".join(r5) + ") e ninguém nomeado para aprovar")

    cred = p.get("credencial", {})
    if not cred.get("escopo"):
        erros.append("credencial sem escopo escrito (o que ela abre?)")
    else:
        pontos += 1
    if not cred.get("exclusiva"):
        avisos.append("credencial compartilhada com outro agente ou projeto")
    else:
        pontos += 1

    if not p.get("registro", False):
        erros.append("registro desligado: sem registro não há auditoria")
    else:
        pontos += 1

    if not p.get("desligar"):
        erros.append("sem botão de desligar: como parar este agente agora?")
    else:
        pontos += 1

    ev = p.get("evals", {})
    if not ev.get("arquivo"):
        avisos.append("sem bateria de evals: troca de modelo vai às cegas")
    else:
        pontos += 1

    if teto_n >= 3 and not ev.get("arquivo"):
        erros.append(f"teto R{teto_n} exige evals rodando antes de cada mudança")
    if isinstance(al, int) and al >= 5 and not p.get("alarme"):
        erros.append(f"AL{al} roda sozinho: precisa de alarme que chama uma pessoa quando sai da regra")

    nota = min(pontos, 10)
    return {"nota": nota, "de": 10, "aprovada": not erros and nota >= 8, "erros": erros, "avisos": avisos}
