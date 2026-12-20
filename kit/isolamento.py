"""Isolamento entre projetos e clientes: lê um registro de acessos e acusa o que cruzou a fronteira sem permissão.

Registro (JSONL), uma linha por acesso:
{"sessao": "s1", "agente": "redator", "projeto": "cliente-a", "recurso_projeto": "cliente-b", "acao": "ler", "credencial": "k1"}
Permissões entre projetos (JSON, lista): [{"de": "cliente-a", "para": "compartilhado", "acao": "ler"}]
"""
from __future__ import annotations

import json
from pathlib import Path

CHECKLIST = {
    "pt": [
        "Cada projeto ou cliente tem uma identidade própria (conta, chave, usuário de serviço).",
        "Credenciais e segredos ficam separados por projeto; nenhuma chave serve a dois clientes.",
        "Leitura e escrita estão delimitadas: o agente só enxerga a pasta, o banco e a caixa do projeto dele.",
        "Todo acesso entre projetos é registrado (quem, quando, o quê, de onde para onde).",
        "Um teste tenta acessar o vizinho de propósito e precisa ser bloqueado.",
        "Cada agente e cada motor compartilhado tem permissões próprias, inclusive os de monitoramento.",
    ],
    "en": [
        "Each project or client has its own identity (account, key, service user).",
        "Credentials and secrets are separated per project; no key serves two clients.",
        "Read and write are scoped: the agent only sees its own project's folder, database and inbox.",
        "Every cross-project access is logged (who, when, what, from where to where).",
        "A test deliberately tries to reach the neighbour, and it must be blocked.",
        "Each agent and each shared engine has its own permissions, monitoring agents included.",
    ],
    "es": [
        "Cada proyecto o cliente tiene identidad propia (cuenta, clave, usuario de servicio).",
        "Credenciales y secretos separados por proyecto; ninguna clave sirve a dos clientes.",
        "Lectura y escritura delimitadas: el agente solo ve la carpeta, la base y el buzón de su proyecto.",
        "Todo acceso entre proyectos queda registrado (quién, cuándo, qué, de dónde a dónde).",
        "Una prueba intenta acceder al vecino a propósito y debe ser bloqueada.",
        "Cada agente y cada motor compartido tiene permisos propios, también los de monitoreo.",
    ],
}


def ler_jsonl(caminho: str | Path) -> list[dict]:
    return [json.loads(l) for l in Path(caminho).read_text(encoding="utf-8").splitlines() if l.strip()]


def analisar(acessos: list[dict], permissoes: list[dict] | None = None) -> dict:
    permitido = {(p["de"], p["para"], p.get("acao", "ler")) for p in (permissoes or [])}
    cruzados, indevidos = [], []
    cred_projetos: dict[str, set] = {}
    for a in acessos:
        if a.get("credencial"):
            cred_projetos.setdefault(a["credencial"], set()).add(a["projeto"])
        if a["projeto"] == a["recurso_projeto"]:
            continue
        cruzados.append(a)
        ok = (a["projeto"], a["recurso_projeto"], a["acao"]) in permitido
        if a["acao"] == "ler" and (a["projeto"], a["recurso_projeto"], "escrever") in permitido:
            ok = True
        if not ok:
            indevidos.append({**a, "gravidade": "crítica" if a["acao"] != "ler" else "alta"})
    compartilhadas = {c: sorted(p) for c, p in cred_projetos.items() if len(p) > 1}
    return {
        "acessos": len(acessos),
        "cruzados": len(cruzados),
        "indevidos": indevidos,
        "credenciais_compartilhadas": compartilhadas,
        "isolado": not indevidos and not compartilhadas,
    }
