# Parte 1 — Básico: saber o que existe, quem responde e o que nunca roda sozinho

Para quem tem de 1 a 20 agentes ou automações (uma pessoa, uma equipe, uma pequena empresa). A meta é que nenhum
agente faça algo que ninguém decidiu. Você não precisa de ferramenta nova: uma planilha, o kit e uma hora por semana.

## 1. Duas réguas diferentes: autonomia (AL) e risco (R)

O erro mais comum é tratar "o quanto o agente faz sozinho" e "o quanto pode dar errado" como a mesma coisa.

- **Autonomia, AL1 a AL6:** quanto o agente trabalha sem você. AL1 você faz tudo; AL2 a IA sugere; AL3 trabalha junto,
  passo a passo; AL4 prepara tudo e você confere antes de sair; AL5 roda sozinha com horário, regra e alarme; AL6 também
  propõe melhorar o próprio jeito de trabalhar (e uma pessoa aprova a mudança).
- **Risco, R1 a R5:** o tamanho do estrago se a ação sair errada.

| Risco | Exemplo | Controle mínimo |
|---|---|---|
| R1 | pesquisar, ler documento público | executa sozinho e registra |
| R2 | gerar rascunho, arquivo local, resumo | executa e uma verificação automática confere |
| R3 | alterar código, configuração, banco | testes antes e plano de reversão pronto |
| R4 | publicar, enviar para fora, mexer em dado de cliente | permissão específica, credencial própria, evidência |
| R5 | pagar, apagar, qualquer coisa irreversível | aprovação humana nomeada, antes, toda vez |

**Um agente AL5 pode ter permissão só para R1 e R2.** Rodar sozinho não quer dizer poder tudo. E **R5 nunca roda
sozinho**, em nenhum nível.

```bash
python3 -m kit regua                                    # a régua
python3 -m kit risco "enviar e-mail de cobrança" --al 5 # R4 → prepara e pede aprovação
python3 -m kit matriz                                   # AL1–AL6 × R1–R5
```

## 2. O inventário: uma linha por agente

Antes de qualquer regra, a lista. Para cada agente, automação ou robô: nome, o que faz, **dono do negócio** (a pessoa que
responde pelo resultado, nunca "TI" nem "o fornecedor"), nível AL, teto de risco, ferramentas que chama, onde guarda o
registro e como se desliga.

Quem já trabalha com IA quase sempre descobre aqui uma "IA na sombra": a automação que alguém ligou e ninguém mais lembra.

## 3. A ficha de política de cada agente

Copie `modelos/politica-agente.json`, preencha e confira:

```bash
python3 -m kit politica minha-politica.json   # nota 0–10, o que falta, sai com erro se reprovar
```

O conferidor reprova quando falta: dono do negócio, teto de risco, ferramenta acima do teto sem pedir aprovação, ferramenta
R5 sem aprovador nomeado, credencial sem escopo, registro desligado, botão de desligar, evals para teto R3 ou mais, alarme
para AL5 ou mais.

## 4. Critério de aceitação antes de começar

Toda entrega de agente começa com uma frase: "está pronto quando…". Sem isso, "pronto" é a opinião do agente. Exemplos:
"12 casos de teste, nenhum crítico falho"; "o lembrete não menciona multa"; "a pessoa X leu 10 amostras e aprovou".

## 5. Registro e botão de desligar

Todo agente grava o que recebeu, o que fez e quando. E todo agente tem um jeito conhecido, testado, de parar agora: tirar a
chave do cofre, desligar o agendamento, revogar o acesso. Se ninguém sabe desligar, o agente não está governado.

## Checklist do Básico (as 5 perguntas do diagnóstico)

1. Existe uma lista de todos os agentes e automações, com um dono do negócio para cada um?
2. Cada ação tem um risco R1–R5 e o R5 só sai com aprovação humana?
3. Todo agente tem registro ligado?
4. Todo agente tem um jeito conhecido de ser desligado agora?
5. Cada entrega tem critério de aceitação escrito antes de começar?

```bash
python3 -m kit maturidade        # responde no terminal; ou --respostas arquivo.json
```

Cinco "sim": você está no Básico. Siga para a [Parte 2 — Avançado](02-avancado.md).
