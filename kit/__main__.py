"""CLI do kit governanca-ia.  python3 -m kit <comando> --help"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import evals, evidencias, isolamento, maturidade, politica, risco, valor

DADOS = Path(__file__).parent / "dados"


def _j(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def cmd_risco(a):
    r = risco.classificar(a.descricao or "", publica=a.publica, dados_cliente=a.dados_cliente, envia_externo=a.envia_externo,
                          altera_sistema=a.altera_sistema, gera_local=a.gera_local, irreversivel=a.irreversivel,
                          pagamento=a.pagamento, exclusao=a.exclusao)
    nome, controle = risco.RISCOS[r["risco"]][a.lingua]
    print(f"RISCO {r['risco']} — {nome}")
    print(f"Controle: {controle}")
    print("Por quê: " + "; ".join(r["motivos"]))
    if a.al:
        d = risco.decidir(a.al, r["risco"], tem_evals=a.tem_evals, tem_reversao=a.tem_reversao,
                          permissao_especifica=a.permissao, teto=a.teto)
        print(f"Agente AL{a.al}: {risco.NOMES_DECISAO[a.lingua][d['decisao']].upper()} ({'; '.join(d['porque'])})")


def cmd_matriz(a):
    print(risco.matriz(a.lingua, tem_evals=a.tem_evals, tem_reversao=a.tem_reversao, permissao_especifica=a.permissao))


def cmd_regua(a):
    for k, v in risco.RISCOS.items():
        print(f"{k}  {v[a.lingua][0]:<55} → {v[a.lingua][1]}")


def cmd_politica(a):
    r = politica.conferir(_j(a.arquivo))
    print(f"POLÍTICA {'APROVADA' if r['aprovada'] else 'REPROVADA'} — nota {r['nota']}/{r['de']}")
    for e in r["erros"]:
        print(f"  ✗ {e}")
    for w in r["avisos"]:
        print(f"  ! {w}")
    return 0 if r["aprovada"] else 1


def cmd_evals(a):
    casos = evals.carregar(a.casos)
    if a.acao == "rodar":
        r = evals.rodar(casos, evals.carregar(a.respostas))
        print(f"EVALS {r['passou']}/{r['total']} ({r['taxa']:.0%}) — críticos falhos: {', '.join(r['criticos_falhos']) or 'nenhum'}")
        for i in r["itens"]:
            if not i["ok"]:
                print(f"  ✗ {i['id']}{' [CRÍTICO]' if i['critico'] else ''}: {'; '.join(i['erros'])}")
        return 0 if not r["criticos_falhos"] else 1
    r = evals.portao(casos, evals.carregar(a.antes), evals.carregar(a.depois), meta=a.meta, minimo_casos=a.minimo)
    print(f"PORTÃO: {'PROMOVE' if r['promove'] else 'NÃO PROMOVE'}")
    print(f"  antes {r['antes']['taxa']:.0%} → depois {r['depois']['taxa']:.0%}")
    print(f"  regressões: {', '.join(r['regressoes']) or 'nenhuma'} · melhorias: {', '.join(r['melhorias']) or 'nenhuma'}")
    for m in r["motivos"]:
        print(f"  · {m}")
    return 0 if r["promove"] else 1


def cmd_evidencias(a):
    if a.acao == "add":
        r = evidencias.adicionar(a.arquivo, a.etapa, a.ref, a.texto, a.quem)
        print(f"gravado #{r['seq']} {r['etapa']} {r['ref']} {r['hash'][:12]}")
        return 0
    r = evidencias.conferir(a.arquivo)
    print(f"EVIDÊNCIAS {r['linhas']} linhas — corrente {'ÍNTEGRA' if r['integra'] else 'QUEBRADA'}")
    for p in r["problemas"]:
        print(f"  ✗ {p}")
    for ref, t in r["tarefas"].items():
        estado = "completa" if t["completa"] else "incompleta"
        extra = ([f"faltam {', '.join(t['faltam'])}"] if t["faltam"] else []) + t["alertas"]
        print(f"  {ref}: {estado}{' — ' + '; '.join(extra) if extra else ''}")
    return 0 if r["integra"] else 1


def cmd_valor(a):
    r = valor.calcular(_j(a.arquivo))
    m = lambda v: valor.fmt_moeda(v, a.lingua)
    print(f"Custo por tarefa antes: {m(r['custo_por_tarefa_antes'])}")
    print(f"{'dia':>4} {'horas eco.':>11} {'custo/aceita':>13} {'aceite':>7} {'erros(pp)':>10} {'ganho líq.':>13} {'ROI':>6}")
    for p in r["pontos"]:
        roi = f"{p['roi']:.0%}" if p["roi"] is not None else "—"
        n1 = lambda v: f"{v:.1f}".replace(".", ",") if a.lingua in ("pt", "es") else f"{v:.1f}"
        print(f"{p['dia']:>4} {n1(p['horas_economizadas']):>11} {m(p['custo_por_tarefa_aceita']):>13} {p['taxa_aceite']:>7.0%} "
              f"{n1(p['reducao_erros_pp']):>10} {m(p['ganho_liquido']):>13} {roi:>6}")
    for al in r["alertas"]:
        print(f"  ! {al}")


def cmd_isolamento(a):
    if a.checklist:
        for i, t in enumerate(isolamento.CHECKLIST[a.lingua], 1):
            print(f"[ ] {i}. {t}")
        return 0
    perms = _j(a.permissoes) if a.permissoes else []
    r = isolamento.analisar(isolamento.ler_jsonl(a.registro), perms)
    print(f"ISOLAMENTO {'OK' if r['isolado'] else 'FALHOU'} — {r['acessos']} acessos, {r['cruzados']} cruzaram projeto")
    for i in r["indevidos"]:
        print(f"  ✗ [{i['gravidade']}] {i['agente']} ({i['projeto']}) {i['acao']} em {i['recurso_projeto']} — sessão {i['sessao']}")
    for c, ps in r["credenciais_compartilhadas"].items():
        print(f"  ✗ credencial {c} usada por {', '.join(ps)}")
    return 0 if r["isolado"] else 1


def cmd_maturidade(a):
    perg = maturidade.PERGUNTAS[a.lingua]
    if a.respostas:
        resp = _j(a.respostas)
    else:
        resp = {}
        for nivel in maturidade.NIVEIS:
            print(f"\n== {maturidade.NOME[a.lingua][nivel]} ==")
            for i, t in perg[nivel]:
                resp[i] = input(f"{t} [s/n] ").strip().lower() in ("s", "sim", "y", "yes", "si", "sí")
    r = maturidade.avaliar(resp, a.lingua)
    print(f"NÍVEL: {r['nome']}  ·  " + "  ".join(f"{maturidade.NOME[a.lingua][k]} {v}" for k, v in r["placar"].items()))
    for t in r["proximas"]:
        print(f"  → {t}")


def cmd_jurisdicao(a):
    d = _j(DADOS / "jurisdicoes.json")
    print(f"{d['aviso']} (consultado em {d['consultado_em']})")
    for cod in [c.strip().upper() for c in a.paises.split(",")]:
        j = d["jurisdicoes"].get(cod)
        if not j:
            print(f"\n{cod}: sem dados no kit (tem: {', '.join(d['jurisdicoes'])})")
            continue
        print(f"\n== {j['nome']} ==")
        for i in j["itens"]:
            print(f"- {i['nome']}: {i['o_que']}")
            for k in ("datas", "multas"):
                if i.get(k):
                    print(f"    {i[k]}")
            print(f"    fonte: {i['fonte']}")
    if a.normas:
        print("\n== Normas e referências globais ==")
        for n in d["normas_globais"]:
            print(f"- {n['nome']}: {n['o_que']}\n    fonte: {n['fonte']}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Governança de sistemas e agentes de IA em 3 níveis.")
    s = p.add_subparsers(dest="cmd", required=True)
    L = dict(choices=["pt", "en", "es"], default="pt")

    x = s.add_parser("risco", help="classifica uma ação em R1–R5 e diz o que o agente pode fazer")
    x.add_argument("descricao", nargs="?")
    for f in ("publica", "dados-cliente", "envia-externo", "altera-sistema", "gera-local", "irreversivel", "pagamento", "exclusao",
              "tem-evals", "tem-reversao", "permissao"):
        x.add_argument(f"--{f}", action="store_true")
    x.add_argument("--al", type=int, choices=range(1, 7))
    x.add_argument("--teto")
    x.add_argument("--lingua", **L)
    x.set_defaults(f=cmd_risco)

    x = s.add_parser("regua", help="mostra a régua R1–R5 e o controle de cada risco")
    x.add_argument("--lingua", **L)
    x.set_defaults(f=cmd_regua)

    x = s.add_parser("matriz", help="tabela AL1–AL6 × R1–R5")
    for f in ("tem-evals", "tem-reversao", "permissao"):
        x.add_argument(f"--{f}", action="store_true")
    x.add_argument("--lingua", **L)
    x.set_defaults(f=cmd_matriz)

    x = s.add_parser("politica", help="confere a ficha de política de um agente (nota 0–10)")
    x.add_argument("arquivo")
    x.set_defaults(f=cmd_politica)

    x = s.add_parser("evals", help="roda a bateria ou decide se a versão nova pode ser promovida")
    x.add_argument("acao", choices=["rodar", "portao"])
    x.add_argument("--casos", required=True)
    x.add_argument("--respostas")
    x.add_argument("--antes")
    x.add_argument("--depois")
    x.add_argument("--meta", type=float, default=0.9)
    x.add_argument("--minimo", type=int, default=10)
    x.set_defaults(f=cmd_evals)

    x = s.add_parser("evidencias", help="livro de evidências com corrente de hash")
    x.add_argument("acao", choices=["add", "conferir"])
    x.add_argument("--arquivo", required=True)
    x.add_argument("--etapa", choices=evidencias.ETAPAS)
    x.add_argument("--ref")
    x.add_argument("--texto")
    x.add_argument("--quem")
    x.set_defaults(f=cmd_evidencias)

    x = s.add_parser("valor", help="linha de base × 30/60/90 dias: horas, custo por entrega aceita, erros, ROI")
    x.add_argument("arquivo")
    x.add_argument("--lingua", **L)
    x.set_defaults(f=cmd_valor)

    x = s.add_parser("isolamento", help="acusa acesso entre projetos e credencial compartilhada")
    x.add_argument("--registro")
    x.add_argument("--permissoes")
    x.add_argument("--checklist", action="store_true")
    x.add_argument("--lingua", **L)
    x.set_defaults(f=cmd_isolamento)

    x = s.add_parser("maturidade", help="diagnóstico Básico / Avançado / Enterprise global (15 perguntas)")
    x.add_argument("--respostas", help="JSON {b1: true, ...}; sem ele, pergunta no terminal")
    x.add_argument("--lingua", **L)
    x.set_defaults(f=cmd_maturidade)

    x = s.add_parser("jurisdicao", help="mapa de leis e normas por país (UE, BR, EUA, CN, UK)")
    x.add_argument("--paises", default="UE,BR,EUA")
    x.add_argument("--normas", action="store_true")
    x.set_defaults(f=cmd_jurisdicao)

    a = p.parse_args(argv)
    if a.cmd == "evals" and a.acao == "rodar" and not a.respostas:
        p.error("evals rodar precisa de --respostas")
    if a.cmd == "evals" and a.acao == "portao" and not (a.antes and a.depois):
        p.error("evals portao precisa de --antes e --depois")
    if a.cmd == "evidencias" and a.acao == "add" and not all([a.etapa, a.ref, a.texto, a.quem]):
        p.error("evidencias add precisa de --etapa --ref --texto --quem")
    if a.cmd == "isolamento" and not a.checklist and not a.registro:
        p.error("isolamento precisa de --registro ou --checklist")
    return a.f(a) or 0


if __name__ == "__main__":
    sys.exit(main())
