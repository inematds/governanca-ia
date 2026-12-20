"""Régua de risco R1–R5 e a decisão risco × autonomia (AL1–AL6).

O nível AL diz QUANTO o agente trabalha sozinho. O risco R diz QUANTO pode dar errado em cada ação.
São duas réguas diferentes: um agente AL5 (roda sozinho) pode ter permissão só para R1 e R2.
"""
from __future__ import annotations

import re
import unicodedata

RISCOS = {
    "R1": {
        "pt": ("Leitura e pesquisa pública", "Executa sozinho e registra"),
        "en": ("Public reading and research", "Runs alone and logs"),
        "es": ("Lectura e investigación pública", "Se ejecuta solo y registra"),
    },
    "R2": {
        "pt": ("Gera conteúdo ou arquivo local", "Executa e uma verificação automática confere o resultado"),
        "en": ("Generates local content or files", "Runs, and an automatic check verifies the result"),
        "es": ("Genera contenido o archivos locales", "Se ejecuta y una verificación automática revisa el resultado"),
    },
    "R3": {
        "pt": ("Altera um sistema (código, configuração, banco)", "Só com testes antes e plano de reversão pronto"),
        "en": ("Changes a system (code, configuration, database)", "Only with tests first and a ready rollback plan"),
        "es": ("Cambia un sistema (código, configuración, base de datos)", "Solo con pruebas antes y plan de reversión listo"),
    },
    "R4": {
        "pt": ("Publica, envia para fora ou mexe em dado de cliente", "Permissão específica, credencial própria e evidência registrada"),
        "en": ("Publishes, sends outside or touches customer data", "Specific permission, its own credential and recorded evidence"),
        "es": ("Publica, envía hacia afuera o toca datos de clientes", "Permiso específico, credencial propia y evidencia registrada"),
    },
    "R5": {
        "pt": ("Pagamento, exclusão ou ação irreversível", "Aprovação humana nomeada, antes, toda vez"),
        "en": ("Payment, deletion or irreversible action", "Named human approval, beforehand, every time"),
        "es": ("Pago, eliminación o acción irreversible", "Aprobación humana con nombre, antes, cada vez"),
    },
}

# Palavras que puxam o risco para cima (PT/EN/ES). A descrição livre só SOBE o risco; nunca desce o que as marcas dizem.
_PALAVRAS = {
    5: r"pag(ar|amento|ue)|transfer|pix|boleto|estorn|reembols|apag|delet|exclu|remov|destru|drop |truncate|cancelar contrato|"
       r"pay|payment|refund|wire|delete|erase|wipe|purge|borrar|elimin|pago|transferencia",
    4: r"publi(car|que|cacao|sh)|post(ar|e )|envi|e-?mail|whatsapp|sms|cliente|paciente|cpf|dados pessoais|contrato|tweet|"
       r"publish|send|customer|client|patient|personal data|enviar|correo|datos personales",
    3: r"alter|deploy|configur|migr|commit|push|instal|atualiz|produ[cç]|banco de dados|servidor|permiss|"
       r"change|modify|update|install|database|server|cambiar|modific|actualiz|servidor",
    2: r"ger(ar|a )|escrev|rascunh|criar arquivo|salvar|resum|traduz|"
       r"generate|write|draft|save|summar|translate|generar|escribir|borrador|guardar|traduc",
}


def _sem_acento(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")


def classificar(descricao: str = "", *, publica: bool = False, dados_cliente: bool = False, envia_externo: bool = False,
                altera_sistema: bool = False, gera_local: bool = False, irreversivel: bool = False,
                pagamento: bool = False, exclusao: bool = False) -> dict:
    """Devolve {'risco': 'R1'..'R5', 'motivos': [...]}. Marcas explícitas valem mais que palavras."""
    nivel, motivos = 1, []

    def sobe(n: int, motivo: str):
        nonlocal nivel
        if n > nivel:
            nivel = n
        motivos.append(motivo)

    if irreversivel or pagamento or exclusao:
        sobe(5, "marca: pagamento/exclusão/irreversível")
    if publica or dados_cliente or envia_externo:
        sobe(4, "marca: publica/dado de cliente/envia para fora")
    if altera_sistema:
        sobe(3, "marca: altera sistema")
    if gera_local:
        sobe(2, "marca: gera arquivo local")
    texto = _sem_acento(descricao)
    for n in (5, 4, 3, 2):
        m = re.search(_PALAVRAS[n], texto)
        if m:
            sobe(n, f"palavra: '{m.group(0).strip()}'")
            break
    if not motivos:
        motivos.append("nenhum sinal de escrita, envio ou exclusão: leitura")
    return {"risco": f"R{nivel}", "motivos": motivos}


def decidir(al: int, risco: str, *, tem_evals: bool = False, tem_reversao: bool = False,
            permissao_especifica: bool = False, teto: str | None = None) -> dict:
    """Decide o que o agente pode fazer com esta ação.

    Resultado em 'decisao': 'executa' (sozinho), 'executa_e_verifica', 'prepara_e_pede' (humano confirma) ou 'bloqueado'.
    """
    r = int(str(risco).upper().lstrip("R"))
    if not 1 <= r <= 5 or not 1 <= al <= 6:
        raise ValueError("AL vai de 1 a 6 e risco de R1 a R5")
    porques = []
    if teto:
        t = int(teto.upper().lstrip("R"))
        if r > t:
            return {"decisao": "prepara_e_pede", "porque": [f"o teto declarado do agente é {teto.upper()}; a ação é R{r}"]}
    if r == 5:
        return {"decisao": "prepara_e_pede", "porque": ["R5 nunca roda sozinho, em nenhum nível de autonomia"]}
    if al <= 2:
        return {"decisao": "prepara_e_pede", "porque": [f"AL{al}: a IA sugere, a pessoa executa"]}
    if al == 3:
        if r == 1:
            return {"decisao": "executa", "porque": ["AL3 executa leitura; o resto é passo a passo com a pessoa"]}
        return {"decisao": "prepara_e_pede", "porque": ["AL3: a pessoa conduz cada passo acima de R1"]}
    if al == 4:
        if r == 1:
            return {"decisao": "executa", "porque": ["leitura: sozinho, com registro"]}
        if r == 2:
            return {"decisao": "executa_e_verifica", "porque": ["AL4 faz R2 e a pessoa revisa antes de sair"]}
        return {"decisao": "prepara_e_pede", "porque": ["AL4 prepara; a pessoa confere antes de R3 ou acima"]}
    # AL5 e AL6
    if r == 1:
        return {"decisao": "executa", "porque": ["leitura: sozinho, com registro"]}
    if r == 2:
        return {"decisao": "executa_e_verifica", "porque": ["R2: sozinho, com verificação automática"]}
    if r == 3:
        if tem_evals and tem_reversao:
            return {"decisao": "executa_e_verifica", "porque": ["R3 liberado: há testes (evals) e plano de reversão"]}
        if not tem_evals:
            porques.append("faltam testes (evals) que rodam antes")
        if not tem_reversao:
            porques.append("falta plano de reversão")
        return {"decisao": "prepara_e_pede", "porque": porques}
    # r == 4
    if permissao_especifica and tem_evals:
        return {"decisao": "executa_e_verifica", "porque": ["R4 liberado: permissão específica + evals; registrar evidência"]}
    if not permissao_especifica:
        porques.append("falta permissão específica para esta ação (escopo, credencial própria)")
    if not tem_evals:
        porques.append("faltam evals que barram a regressão")
    return {"decisao": "prepara_e_pede", "porque": porques}


NOMES_DECISAO = {
    "pt": {"executa": "executa sozinho (com registro)", "executa_e_verifica": "executa e verifica",
           "prepara_e_pede": "prepara e pede aprovação", "bloqueado": "bloqueado"},
    "en": {"executa": "runs alone (logged)", "executa_e_verifica": "runs and verifies",
           "prepara_e_pede": "prepares and asks for approval", "bloqueado": "blocked"},
    "es": {"executa": "se ejecuta solo (con registro)", "executa_e_verifica": "se ejecuta y verifica",
           "prepara_e_pede": "prepara y pide aprobación", "bloqueado": "bloqueado"},
}


def matriz(lingua: str = "pt", **kw) -> str:
    """Tabela AL1–AL6 × R1–R5 em texto."""
    curto = {"executa": "sozinho", "executa_e_verifica": "verifica", "prepara_e_pede": "pede", "bloqueado": "bloq"}
    if lingua == "en":
        curto = {"executa": "alone", "executa_e_verifica": "verify", "prepara_e_pede": "ask", "bloqueado": "block"}
    elif lingua == "es":
        curto = {"executa": "solo", "executa_e_verifica": "verifica", "prepara_e_pede": "pide", "bloqueado": "bloq"}
    linhas = ["      " + "".join(f"{'R' + str(r):<10}" for r in range(1, 6))]
    for al in range(1, 7):
        cel = [curto[decidir(al, f"R{r}", **kw)["decisao"]] for r in range(1, 6)]
        linhas.append(f"AL{al}  " + "".join(f"{c:<10}" for c in cel))
    return "\n".join(linhas)
