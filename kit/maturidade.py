"""Diagnóstico de maturidade em 3 níveis: Básico, Avançado, Enterprise global. 5 perguntas sim/não por nível.

Um nível só conta quando TODAS as perguntas dele são "sim" e o nível de baixo também está completo.
"""
from __future__ import annotations

NIVEIS = ["basico", "avancado", "enterprise"]

NOME = {
    "pt": {"basico": "Básico", "avancado": "Avançado", "enterprise": "Enterprise global", None: "antes do Básico"},
    "en": {"basico": "Basic", "avancado": "Advanced", "enterprise": "Global enterprise", None: "before Basic"},
    "es": {"basico": "Básico", "avancado": "Avanzado", "enterprise": "Enterprise global", None: "antes del Básico"},
}

PERGUNTAS = {
    "pt": {
        "basico": [
            ("b1", "Existe uma lista de todos os agentes e automações em uso, com um dono do negócio para cada um?"),
            ("b2", "Cada ação dos agentes tem um risco R1–R5 e as ações R5 (pagar, apagar, irreversível) só saem com aprovação humana?"),
            ("b3", "Todo agente tem registro ligado (o que pediu, o que fez, quando)?"),
            ("b4", "Todo agente tem um jeito conhecido de ser desligado agora?"),
            ("b5", "Cada entrega tem um critério de aceitação escrito antes de começar?"),
        ],
        "avancado": [
            ("a1", "Cada falha relevante virou um teste, e a bateria roda a cada troca de modelo, prompt ou ferramenta?"),
            ("a2", "Credenciais e permissões são separadas por agente e por projeto (nada de chave compartilhada)?"),
            ("a3", "Existe um livro de evidências que liga pedido, requisito, execução, validação e entrega?"),
            ("a4", "Há linha de base antes da automação e medição aos 30, 60 e 90 dias (horas, custo por entrega aceita, erros, ROI)?"),
            ("a5", "Um teste tenta acessar o projeto vizinho de propósito, e é bloqueado?"),
        ],
        "enterprise": [
            ("e1", "Há um mapa de leis e normas por país onde a empresa opera (ex.: UE, Brasil, EUA), com data da última revisão?"),
            ("e2", "Existe um sistema de gestão de IA (papéis, comitê, revisão periódica) no molde da ISO/IEC 42001 ou do NIST AI RMF?"),
            ("e3", "O portfólio de modelos é trocável (camada entre o sistema e o fornecedor) e cada troca passa pelos evals?"),
            ("e4", "Há resposta a incidente de IA com prazo, dono e comunicação a cliente e autoridade quando a lei exige?"),
            ("e5", "Dados de cada cliente e região ficam onde o contrato e a lei mandam (residência de dados) e isso é auditado?"),
        ],
    },
    "en": {
        "basico": [
            ("b1", "Is there a list of every agent and automation in use, each with a business owner?"),
            ("b2", "Does each agent action have an R1–R5 risk, with R5 actions (pay, delete, irreversible) only going out with human approval?"),
            ("b3", "Does every agent have logging on (what was asked, what it did, when)?"),
            ("b4", "Does every agent have a known way to be switched off right now?"),
            ("b5", "Does every delivery have an acceptance criterion written before work starts?"),
        ],
        "avancado": [
            ("a1", "Has every relevant failure become a test, and does the suite run on every model, prompt or tool change?"),
            ("a2", "Are credentials and permissions separated per agent and per project (no shared keys)?"),
            ("a3", "Is there an evidence ledger linking request, requirement, execution, validation and delivery?"),
            ("a4", "Is there a baseline before automating and measurement at 30, 60 and 90 days (hours, cost per accepted delivery, errors, ROI)?"),
            ("a5", "Does a test deliberately try to reach the neighbouring project, and get blocked?"),
        ],
        "enterprise": [
            ("e1", "Is there a map of laws and standards per country of operation (e.g. EU, Brazil, US), with the date of the last review?"),
            ("e2", "Is there an AI management system (roles, committee, periodic review) shaped on ISO/IEC 42001 or the NIST AI RMF?"),
            ("e3", "Is the model portfolio swappable (a layer between system and vendor), with every swap going through the evals?"),
            ("e4", "Is there AI incident response with deadline, owner and notice to clients and authorities where the law requires it?"),
            ("e5", "Does each client's and region's data stay where contract and law require (data residency), and is that audited?"),
        ],
    },
    "es": {
        "basico": [
            ("b1", "¿Existe una lista de todos los agentes y automatizaciones en uso, con un dueño del negocio para cada uno?"),
            ("b2", "¿Cada acción de los agentes tiene un riesgo R1–R5 y las acciones R5 (pagar, borrar, irreversible) solo salen con aprobación humana?"),
            ("b3", "¿Todo agente tiene el registro encendido (qué se pidió, qué hizo, cuándo)?"),
            ("b4", "¿Todo agente tiene una forma conocida de apagarse ahora mismo?"),
            ("b5", "¿Cada entrega tiene un criterio de aceptación escrito antes de empezar?"),
        ],
        "avancado": [
            ("a1", "¿Cada falla relevante se volvió una prueba, y la batería corre en cada cambio de modelo, prompt o herramienta?"),
            ("a2", "¿Credenciales y permisos están separados por agente y por proyecto (sin claves compartidas)?"),
            ("a3", "¿Existe un libro de evidencias que une pedido, requisito, ejecución, validación y entrega?"),
            ("a4", "¿Hay línea base antes de automatizar y medición a los 30, 60 y 90 días (horas, costo por entrega aceptada, errores, ROI)?"),
            ("a5", "¿Una prueba intenta acceder al proyecto vecino a propósito, y es bloqueada?"),
        ],
        "enterprise": [
            ("e1", "¿Hay un mapa de leyes y normas por país donde opera la empresa (p. ej. UE, Brasil, EE. UU.), con fecha de la última revisión?"),
            ("e2", "¿Existe un sistema de gestión de IA (roles, comité, revisión periódica) al estilo de ISO/IEC 42001 o del NIST AI RMF?"),
            ("e3", "¿El portafolio de modelos es intercambiable (una capa entre el sistema y el proveedor) y cada cambio pasa por los evals?"),
            ("e4", "¿Hay respuesta a incidentes de IA con plazo, dueño y aviso a clientes y autoridades cuando la ley lo exige?"),
            ("e5", "¿Los datos de cada cliente y región quedan donde el contrato y la ley mandan (residencia de datos), y eso se audita?"),
        ],
    },
}


def avaliar(respostas: dict, lingua: str = "pt") -> dict:
    """respostas: {"b1": true, ...}. Devolve o nível atingido, o placar por nível e as próximas 3 ações."""
    perg = PERGUNTAS[lingua]
    placar, atingido, faltando = {}, None, []
    completo_abaixo = True
    for nivel in NIVEIS:
        ids = [i for i, _ in perg[nivel]]
        sim = [i for i in ids if respostas.get(i)]
        placar[nivel] = f"{len(sim)}/{len(ids)}"
        if completo_abaixo and len(sim) == len(ids):
            atingido = nivel
        else:
            completo_abaixo = False
        faltando += [(nivel, i, t) for i, t in perg[nivel] if not respostas.get(i)]
    return {
        "nivel": atingido,
        "nome": NOME[lingua][atingido],
        "placar": placar,
        "proximas": [t for _, _, t in faltando[:3]],
    }
