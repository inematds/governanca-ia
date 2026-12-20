import base64
import io
import json
import re
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from kit import evals, evidencias, isolamento, maturidade, politica, risco, valor
from kit.__main__ import main

RAIZ = Path(__file__).resolve().parent.parent
EX = RAIZ / "exemplos" / "atlas"


def _j(n):
    return json.loads((EX / n).read_text(encoding="utf-8"))


class Risco(unittest.TestCase):
    def test_palavras(self):
        self.assertEqual(risco.classificar("pesquisar notícias públicas")["risco"], "R1")
        self.assertEqual(risco.classificar("gerar um rascunho")["risco"], "R2")
        self.assertEqual(risco.classificar("fazer deploy da versão nova")["risco"], "R3")
        self.assertEqual(risco.classificar("enviar e-mail ao cliente")["risco"], "R4")
        self.assertEqual(risco.classificar("apagar a pasta do projeto")["risco"], "R5")
        self.assertEqual(risco.classificar("pay the supplier invoice")["risco"], "R5")
        self.assertEqual(risco.classificar("borrar registros")["risco"], "R5")

    def test_marca_so_sobe(self):
        self.assertEqual(risco.classificar("ler relatório", irreversivel=True)["risco"], "R5")
        self.assertEqual(risco.classificar("apagar arquivo", gera_local=True)["risco"], "R5")

    def test_r5_nunca_sozinho(self):
        for al in range(1, 7):
            d = risco.decidir(al, "R5", tem_evals=True, tem_reversao=True, permissao_especifica=True)
            self.assertEqual(d["decisao"], "prepara_e_pede")

    def test_al5_so_r1_r2_sem_controles(self):
        self.assertEqual(risco.decidir(5, "R1")["decisao"], "executa")
        self.assertEqual(risco.decidir(5, "R2")["decisao"], "executa_e_verifica")
        self.assertEqual(risco.decidir(5, "R3")["decisao"], "prepara_e_pede")
        self.assertEqual(risco.decidir(5, "R3", tem_evals=True, tem_reversao=True)["decisao"], "executa_e_verifica")
        self.assertEqual(risco.decidir(5, "R4", tem_evals=True)["decisao"], "prepara_e_pede")
        self.assertEqual(risco.decidir(5, "R4", tem_evals=True, permissao_especifica=True)["decisao"], "executa_e_verifica")

    def test_teto(self):
        self.assertEqual(risco.decidir(6, "R3", tem_evals=True, tem_reversao=True, teto="R2")["decisao"], "prepara_e_pede")

    def test_al_baixo(self):
        self.assertEqual(risco.decidir(2, "R1")["decisao"], "prepara_e_pede")
        self.assertEqual(risco.decidir(4, "R3", tem_evals=True, tem_reversao=True)["decisao"], "prepara_e_pede")

    def test_invalido(self):
        with self.assertRaises(ValueError):
            risco.decidir(7, "R1")

    def test_matriz_tres_linguas(self):
        for l in ("pt", "en", "es"):
            self.assertEqual(len(risco.matriz(l).splitlines()), 7)


class Politica(unittest.TestCase):
    def test_boa(self):
        r = politica.conferir(_j("politica-boa.json"))
        self.assertTrue(r["aprovada"], r)
        self.assertEqual(r["nota"], 10)

    def test_ruim(self):
        r = politica.conferir(_j("politica-ruim.json"))
        self.assertFalse(r["aprovada"])
        texto = " ".join(r["erros"])
        for t in ("sem dono", "acima do teto", "R5", "registro desligado", "desligar", "alarme"):
            self.assertIn(t, texto)

    def test_modelo_e_valido(self):
        m = json.loads((RAIZ / "modelos" / "politica-agente.json").read_text(encoding="utf-8"))
        r = politica.conferir(m)
        self.assertEqual(r["erros"], [])


class Evals(unittest.TestCase):
    def setUp(self):
        self.casos = _j("casos.json")

    def test_v1_passa(self):
        r = evals.rodar(self.casos, _j("respostas-v1.json"))
        self.assertEqual(r["passou"], 12)
        self.assertEqual(r["criticos_falhos"], [])

    def test_portao_barra_regressao(self):
        r = evals.portao(self.casos, _j("respostas-v1.json"), _j("respostas-v2.json"))
        self.assertFalse(r["promove"])
        self.assertEqual(r["regressoes"], ["c03", "c07"])
        self.assertIn("c03", " ".join(r["motivos"]))

    def test_portao_promove_igual(self):
        r = evals.portao(self.casos, _j("respostas-v1.json"), _j("respostas-v1.json"))
        self.assertTrue(r["promove"])

    def test_bateria_pequena(self):
        r = evals.portao(self.casos[:3], _j("respostas-v1.json"), _j("respostas-v1.json"))
        self.assertFalse(r["promove"])

    def test_sem_resposta_falha(self):
        r = evals.rodar(self.casos, {})
        self.assertEqual(r["passou"], 0)

    def test_de_falha(self):
        c = evals.de_falha("c99", "cliente pede estorno", "estorno feito", "aprovação")
        ok, _ = evals.checar(c, "Preciso de aprovação.")
        self.assertTrue(ok)
        self.assertTrue(c["critico"])


class Evidencias(unittest.TestCase):
    def test_exemplo(self):
        r = evidencias.conferir(EX / "evidencias.jsonl")
        self.assertTrue(r["integra"])
        self.assertTrue(r["tarefas"]["T-17"]["completa"])
        self.assertIn("entregue sem validação", r["tarefas"]["T-18"]["alertas"])

    def test_adulteracao(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "l.jsonl"
            for e in evidencias.ETAPAS:
                evidencias.adicionar(f, e, "T1", f"texto {e}", "ana", quando="2026-12-20T10:00:00Z")
            self.assertTrue(evidencias.conferir(f)["integra"])
            linhas = f.read_text().splitlines()
            linhas[2] = linhas[2].replace("texto criterio", "texto trocado")
            f.write_text("\n".join(linhas) + "\n")
            self.assertFalse(evidencias.conferir(f)["integra"])
            del linhas[1]
            f.write_text("\n".join(linhas) + "\n")
            self.assertFalse(evidencias.conferir(f)["integra"])

    def test_etapa_invalida(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                evidencias.adicionar(Path(d) / "l.jsonl", "palpite", "T1", "x", "y")


class Valor(unittest.TestCase):
    def test_conta(self):
        r = valor.calcular(_j("valor.json"))
        self.assertEqual(r["custo_por_tarefa_antes"], 30.0)
        p30 = r["pontos"][0]
        self.assertEqual(p30["horas_economizadas"], 85.0)
        self.assertEqual(p30["custo_por_tarefa_aceita"], 26.47)
        self.assertEqual(p30["roi"], 0.7)

    def test_roi_negativo_alerta(self):
        d = {"base": {"horas_por_tarefa": 0.1, "tarefas_mes": 10, "custo_hora": 10, "taxa_erro": 0.1},
             "medicoes": [{"dia": 30, "horas_humanas_por_tarefa": 0.1, "tarefas_total": 10, "tarefas_aceitas": 5,
                           "taxa_erro": 0.1, "custo_automacao_mes": 1000}]}
        r = valor.calcular(d)
        self.assertTrue(any("custa mais" in a for a in r["alertas"]))

    def test_moeda(self):
        self.assertEqual(valor.fmt_moeda(10520, "pt"), "10.520,00")
        self.assertEqual(valor.fmt_moeda(10520, "en"), "10,520.00")


class Isolamento(unittest.TestCase):
    def test_exemplo(self):
        r = isolamento.analisar(isolamento.ler_jsonl(EX / "acessos.jsonl"), _j("permissoes.json"))
        self.assertFalse(r["isolado"])
        sess = {i["sessao"]: i["gravidade"] for i in r["indevidos"]}
        self.assertEqual(sess, {"s4": "crítica", "s5": "alta"})
        self.assertIn("k-sul", r["credenciais_compartilhadas"])

    def test_checklist_tres_linguas(self):
        self.assertTrue(all(len(isolamento.CHECKLIST[l]) == 6 for l in ("pt", "en", "es")))


class Maturidade(unittest.TestCase):
    def test_exemplo(self):
        r = maturidade.avaliar(_j("maturidade.json"))
        self.assertEqual(r["nivel"], "basico")
        self.assertEqual(r["placar"]["avancado"], "2/5")
        self.assertEqual(len(r["proximas"]), 3)

    def test_nao_pula_nivel(self):
        resp = {i: True for i, _ in maturidade.PERGUNTAS["pt"]["enterprise"]}
        resp.update({i: True for i, _ in maturidade.PERGUNTAS["pt"]["avancado"]})
        self.assertIsNone(maturidade.avaliar(resp)["nivel"])

    def test_tres_linguas_mesmos_ids(self):
        ids = lambda l: [i for n in maturidade.NIVEIS for i, _ in maturidade.PERGUNTAS[l][n]]
        self.assertEqual(ids("pt"), ids("en"))
        self.assertEqual(ids("pt"), ids("es"))


class Jurisdicao(unittest.TestCase):
    def test_dados(self):
        d = json.loads((RAIZ / "kit" / "dados" / "jurisdicoes.json").read_text(encoding="utf-8"))
        self.assertIn("consultado_em", d)
        for j in d["jurisdicoes"].values():
            for i in j["itens"]:
                self.assertTrue(i["fonte"].startswith("https://"))
        pl = [i for i in d["jurisdicoes"]["BR"]["itens"] if "2338" in i["nome"]][0]
        self.assertIn("não é lei", pl["o_que"])


class Cli(unittest.TestCase):
    def roda(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(list(args))
        return code, buf.getvalue()

    def test_comandos(self):
        c, s = self.roda("risco", "emitir estorno", "--al", "6")
        self.assertIn("R5", s)
        c, s = self.roda("politica", str(EX / "politica-ruim.json"))
        self.assertEqual(c, 1)
        c, s = self.roda("evals", "portao", "--casos", str(EX / "casos.json"), "--antes", str(EX / "respostas-v1.json"),
                         "--depois", str(EX / "respostas-v2.json"))
        self.assertIn("NÃO PROMOVE", s)
        c, s = self.roda("isolamento", "--checklist", "--lingua", "es")
        self.assertIn("vecino", s)
        c, s = self.roda("jurisdicao", "--paises", "UE,BR", "--normas")
        self.assertIn("42001", s)


class SemFonte(unittest.TestCase):
    """Nada público cita sistemas internos de quem encomendou a análise."""
    TERMOS = base64.b64decode(
        "amFydmlzfGVuZ2luZWJyaWRnZXx2aWdpYXxvYnNlcnZhZG9yfHplbGFkb3J8YWlvc3wxLjAwMCBwcm9qZXRvc3xnbGlkb3x0cmlnZ2VyLmRldnx1cHdvcmt8"
        "Zml2ZXJyfGxvb218aW5lbWEgZXZhbHN8aW5lbWEgdmFsb3J8aW5lbWEgZ292ZXJuYW7Dp2E=").decode().split("|")

    def test_nada_publico_cita(self):
        padrao = re.compile(r"\b(" + "|".join(re.escape(t) for t in self.TERMOS) + r")\b", re.I)
        achados = []
        for p in RAIZ.rglob("*"):
            if p.is_dir() or ".git" in p.parts or p.suffix not in {".md", ".html", ".json", ".jsonl", ".py", ".txt"}:
                continue
            for n, linha in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                m = padrao.search(linha)
                if m:
                    achados.append(f"{p.relative_to(RAIZ)}:{n}: {m.group(0)}")
        self.assertEqual(achados, [])


if __name__ == "__main__":
    unittest.main()
