# governanca-ia — governança de sistemas e agentes de IA em 3 níveis

[![governanca-ia](guia/assets/banner.jpg)](https://inematds.github.io/governanca-ia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Hoje o seu agente pode enviar, publicar, pagar ou apagar sem que ninguém tenha decidido isso. Com este kit, ele só faz
sozinho o que alguém decidiu, e prova o que fez. É um método geral, para qualquer empresa e qualquer ferramenta
(Claude, Codex, modelos abertos, n8n, o que você usar), em três partes:

- **Básico:** inventário de agentes com dono, a **régua de risco R1–R5** separada do nível de autonomia AL1–AL6, ficha de
  política, critério de aceitação, registro e botão de desligar.
- **Avançado:** evals de regressão (cada falha vira teste e a versão nova só sobe se não piorar), livro de evidências,
  isolamento entre projetos e clientes, valor medido aos 30, 60 e 90 dias.
- **Enterprise global:** sistema de gestão de IA (NIST AI RMF, ISO/IEC 42001), mapa de leis por país (AI Act, LGPD,
  PL 2338, EUA, China, Reino Unido), riscos de agentes (OWASP), portfólio de modelos trocável, residência de dados e
  resposta a incidente.

O kit é Python 3, sem dependências e sem internet. O guia vem em português, inglês e espanhol. No kit, a régua, a classificação de risco, a matriz, o
checklist de isolamento e o diagnóstico de maturidade também saem em inglês e espanhol; os outros comandos respondem em
português.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/governanca-ia/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=Pqq6Ec6VAlU

🎬 Vídeo: https://www.youtube.com/watch?v=5Aln8R7CsEA

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Pedido para colar na sua IA

```text
Use o kit governanca-ia (https://github.com/inematds/governanca-ia) para governar os agentes e automações da minha empresa. Primeiro me pergunte quais agentes existem, o que cada um faz, quem é o dono do negócio de cada um e quais ferramentas eles chamam. Depois: (1) classifique cada ação na régua R1–R5 (R1 leitura, R2 gera local, R3 altera sistema, R4 publica/envia/dado de cliente, R5 pagamento/exclusão/irreversível) e diga, pelo nível de autonomia AL1–AL6 de cada agente, o que ele executa sozinho e o que prepara e pede aprovação (R5 nunca sozinho); (2) preencha uma ficha de política por agente no formato de modelos/politica-agente.json; (3) diga em que nível eu estou (Básico, Avançado ou Enterprise global) e as 3 próximas ações. Se você puder rodar programas aqui, baixe o kit e confira com: python3 -m kit politica <ficha.json> e python3 -m kit maturidade. Minha empresa é:
```

## As 3 partes

| Parte | Para quem | Documento | Comandos |
|---|---|---|---|
| 1. Básico | 1 a 20 agentes, uma equipe | [docs/01-basico.md](docs/01-basico.md) | `regua`, `risco`, `matriz`, `politica`, `maturidade` |
| 2. Avançado | dezenas de agentes, vários clientes | [docs/02-avancado.md](docs/02-avancado.md) | `evals`, `evidencias`, `isolamento`, `valor` |
| 3. Enterprise global | vários países, fornecedores e leis | [docs/03-enterprise-global.md](docs/03-enterprise-global.md) | `jurisdicao` |

## A régua de risco

| Risco | Exemplo | Controle mínimo |
|---|---|---|
| R1 | pesquisar, ler documento público | executa sozinho e registra |
| R2 | gerar rascunho ou arquivo local | executa e uma verificação automática confere |
| R3 | alterar código, configuração, banco | testes antes e plano de reversão pronto |
| R4 | publicar, enviar para fora, dado de cliente | permissão específica, credencial própria, evidência |
| R5 | pagar, apagar, irreversível | aprovação humana nomeada, antes, toda vez |

Um agente AL5 (roda sozinho) pode ter permissão só para R1 e R2. Autonomia diz quanto ele trabalha sem você; risco diz
quanto pode dar errado.

## Comandos

| comando | o que faz |
|---|---|
| `regua` | a régua R1–R5 com o controle de cada risco; `--lingua en/es` |
| `risco "<ação>" [--al N]` | classifica a ação e diz se o agente executa, executa e verifica, ou prepara e pede aprovação |
| `matriz` | tabela AL1–AL6 × R1–R5; `--tem-evals --tem-reversao --permissao` mostra o que cada controle libera |
| `politica <ficha.json>` | confere a ficha de política de um agente: nota 0–10 e o que falta |
| `evals rodar` / `evals portao` | roda a bateria; decide se a versão nova pode ser promovida (zero crítico, zero regressão, meta) |
| `evidencias add` / `conferir` | livro de evidências com corrente de hash; acusa entrega sem validação e linha adulterada |
| `isolamento` | acusa acesso entre projetos sem permissão e credencial compartilhada; `--checklist` |
| `valor <arquivo.json>` | linha de base × 30/60/90 dias: horas economizadas, custo por entrega aceita, erros, ROI |
| `maturidade` | 15 perguntas: em que nível você está (Básico, Avançado, Enterprise global) e as 3 próximas ações |
| `jurisdicao --paises UE,BR,EUA` | mapa de leis e normas por país com fonte e data da consulta; `--normas` |

## Quanto custa

O guia e o kit são gratuitos, e o programa roda no seu computador sem cobrar por uso. Você só gasta se pedir ajuda a uma IA, como Claude Code ou Codex: aí conta o limite da sua assinatura. Confira o preço no site oficial. Dá para fazer tudo à mão, sem IA.

- **🧠 IA:** Opcional. Faz perguntas sobre seus agentes, classifica as ações, preenche as fichas e sugere próximos passos. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Régua de risco, nota da ficha, testes, evidências, isolamento, conta de valor e mapa de leis. Roda em Python 3, sem internet e sem gastar IA.

## O que vem no kit

Este kit serve para você decidir o que cada agente de IA pode fazer sozinho, ver o que ainda falta controlar e guardar a prova do que foi feito. Para isso, você recebe:

**As peças principais**

- **[Régua de risco R1 a R5](kit/risco.py)**: classifica a ação que você descreve e diz se o agente pode executar ou se precisa pedir aprovação.
- **[Ficha de política e conferidor](modelos/politica-agente.json)**: registra dono, limites e como desligar cada agente; o conferidor dá nota de 0 a 10 e aponta o que falta.
- **[Diagnóstico de maturidade](kit/maturidade.py)**: faz 15 perguntas de sim ou não, mostra o seu nível e sugere até 3 próximas ações.
- **[Teste antes de trocar de versão](kit/evals.py)**: compara respostas salvas da versão antiga e da nova e diz se a nova pode subir ou se piorou.
- **[Livro de evidências](kit/evidencias.py)**: guarda cada etapa, do pedido à entrega, e acusa linha alterada ou entrega sem validação.
- **[Separação entre clientes](kit/isolamento.py)**: lê o registro de acessos que você exporta e acusa acesso sem permissão e chave usada em mais de um projeto.
- **[Conta de valor](kit/valor.py)**: calcula horas economizadas, custo, erros e retorno aos 30, 60 e 90 dias, com os números que você informa.
- **[Mapa de leis por país](kit/dados/jurisdicoes.json)**: lista leis e normas de UE, Brasil, EUA, China e Reino Unido, com fonte e data; não é parecer jurídico.

**O que vem junto**

- **[Método em 3 partes](docs/)**: explica o que fazer no Básico, no Avançado e no Enterprise global, com 5 perguntas de checagem em cada um.
- **[Playbook passo a passo](PLAYBOOK.md)**: leva da pasta vazia ao primeiro agente governado, com pedidos prontos para a IA e conferência semanal.
- **[Exemplo da empresa Atlas](exemplos/atlas/)**: mostra fichas, casos de teste, evidências, acessos e valores de uma empresa fictícia, com números inventados.
- **[Testes do kit](tests/test_kit.py)**: confere se as funções do programa respondem como esperado no seu computador.

## O processo, do início ao fim

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/governanca-ia && cd governanca-ia` | 🧠 ou 🤖 |
| 2 | Testar | `python3 -m unittest discover -s tests -t .` → `Ran 31 tests … OK` | ⚙️ |
| 3 | Ver onde você está | `python3 -m kit maturidade` (15 perguntas sim/não) | 🧠 + ⚙️ |
| 4 | Fazer o inventário | uma linha por agente: o que faz, dono do negócio, AL, ferramentas | 🧠 ou 🤖 |
| 5 | Classificar as ações | `python3 -m kit risco "<ação>" --al <N>` para cada ferramenta | ⚙️ |
| 6 | Ficha de política | copiar `modelos/politica-agente.json`, preencher, `python3 -m kit politica <ficha>` até aprovar | 🧠 + ⚙️ |
| 7 | Bateria de evals | cada falha vira caso em `casos.json`; `python3 -m kit evals portao` a cada troca | 🧠 + ⚙️ |
| 8 | Livro de evidências | `python3 -m kit evidencias add …` em cada etapa; `conferir` antes de entregar | ⚙️ |
| 9 | Isolamento | exportar o registro de acessos; `python3 -m kit isolamento --registro …` | ⚙️ |
| 10 | Valor | linha de base antes; `python3 -m kit valor` aos 30, 60 e 90 dias | 🧠 + ⚙️ |
| 11 | Mapa de leis (enterprise) | `python3 -m kit jurisdicao --paises <onde você opera> --normas`, conferir as fontes | 🧠 |
| 12 | Revisar | a cada trimestre: inventário, régua, evals, indicadores; `maturidade` de novo | 🧠 |

## Conteúdo

| pasta | o quê |
|---|---|
| `kit/` | o programa (Python 3, sem dependências) |
| `kit/dados/jurisdicoes.json` | o mapa de leis e normas, com fonte e data da consulta |
| `docs/` | as 3 partes: Básico, Avançado, Enterprise global |
| `modelos/politica-agente.json` | ficha de política para copiar |
| `exemplos/atlas/` | empresa fictícia: política boa e ruim, 12 casos de eval, duas versões, evidências, acessos, valor |
| `PLAYBOOK.md` | da pasta vazia ao primeiro agente governado |

## Cuidados

- O mapa de leis é ponto de partida para estudo, consultado em 20/12/2026. Não é parecer jurídico: confira a fonte e a data.
- A Atlas e os números do exemplo são inventados. O ROI do kit é a sua conta, com as suas premissas.
- A escada de autonomia AL1–AL5 é a do kit [Níveis de autonomia](https://inematds.github.io/niveis-autonomia/guia/); o AL6
  vem do [Controle AL6](https://github.com/inematds/controle-al6).

## Testes

```bash
python3 -m unittest discover -s tests -t .
```

Projetos e cursos gratuitos: https://inema.club · Licença MIT.
