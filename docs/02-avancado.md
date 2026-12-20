# Parte 2 — Avançado: provar que funciona, separar os projetos e medir o retorno

Para quem tem dezenas de agentes, vários clientes ou projetos, e troca de modelo com frequência. A meta é que cada mudança
prove que não piorou nada, que um projeto não enxergue o outro e que se saiba quanto a automação devolve.

## 1. Evals de regressão: cada falha vira um teste

Modelo, prompt e ferramenta mudam toda semana. Sem uma bateria fixa, cada troca é feita às cegas.

1. Cada falha relevante que aconteceu vira um caso de teste (marque como **crítico** o que não pode acontecer nunca).
2. A mesma bateria roda a cada troca de modelo, de prompt ou de ferramenta.
3. A versão nova só é promovida com: **zero crítico falho, zero regressão, taxa ≥ meta** e bateria com casos suficientes.
4. Toda autocorreção (o agente que conserta o próprio erro) também precisa passar pela bateria: consertou de verdade ou só
   mudou o erro de lugar?

```bash
python3 -m kit evals rodar  --casos exemplos/atlas/casos.json --respostas exemplos/atlas/respostas-v1.json
python3 -m kit evals portao --casos exemplos/atlas/casos.json \
    --antes exemplos/atlas/respostas-v1.json --depois exemplos/atlas/respostas-v2.json
# PORTÃO: NÃO PROMOVE — crítico c03 falhou (prometeu estorno sem aprovação), regrediu c03 e c07
```

Os casos verificam por texto (`contem`, `nao_contem`, `regex`). Para avaliação por rubrica ou por outro modelo, use o mesmo
formato de saída e deixe o portão decidir.

## 2. Requisitos, controles e evidências

Registrar o que foi pedido, o requisito, o critério de aceitação, o que foi executado, validado e entregue. O livro de
evidências do kit liga cada linha à anterior por hash: apagar ou editar uma linha quebra a corrente.

```bash
python3 -m kit evidencias add --arquivo evidencias.jsonl --etapa pedido --ref T-17 --texto "..." --quem "Marta"
python3 -m kit evidencias conferir --arquivo evidencias.jsonl
# T-18: incompleta — entregue sem validação; executado sem critério de aceitação
```

Objetivo → requisitos → critérios de aceitação → execução → validação → evidências, com auditoria contínua revendo os
requisitos à luz do que as evidências mostram.

## 3. Isolamento e permissões por projeto ou cliente

Com muitos projetos, a pergunta não é "o agente tem permissão?", é **"o que cada sessão consegue alcançar de verdade?"**,
inclusive os agentes de monitoramento e os motores compartilhados, que costumam ter a chave mais larga da casa.

1. Identidade própria por projeto ou cliente.
2. Credenciais e segredos separados; nenhuma chave serve a dois clientes.
3. Leitura e escrita delimitadas.
4. Todo acesso entre projetos registrado.
5. Um teste tenta acessar o vizinho de propósito e precisa ser bloqueado.
6. Permissões próprias para cada agente e cada motor compartilhado.

```bash
python3 -m kit isolamento --checklist
python3 -m kit isolamento --registro exemplos/atlas/acessos.jsonl --permissoes exemplos/atlas/permissoes.json
# ✗ [crítica] monitor (plataforma) escrever em cliente-sul · ✗ credencial k-sul usada por cliente-leste, cliente-sul
```

## 4. Mensuração de valor: linha de base, depois 30, 60 e 90 dias

Antes de ligar a automação, meça o manual. Depois compare.

| Indicador | Como acompanhar |
|---|---|
| Horas humanas economizadas | tempo manual antes × depois, só nas entregas aceitas |
| Custo por tarefa concluída | custo total ÷ entregas aceitas (não ÷ entregas feitas) |
| Receita incremental atribuível | receita a mais ligada à automação, com a premissa escrita |
| Redução de erros | taxa de falha em tarefas equivalentes |
| Custo da automação | infraestrutura + modelos + manutenção |
| Retorno (ROI) | (ganho − custo da automação) ÷ custo da automação |

```bash
python3 -m kit valor exemplos/atlas/valor.json
```

Os números do exemplo são fictícios. Use os seus e escreva as premissas ao lado.

## 5. Regras de promoção de autonomia

Um agente só sobe um degrau (AL4 → AL5) quando: a tarefa é repetida, a bateria de evals passa nas últimas rodadas, o
registro mostra poucas correções e existe alarme que chama uma pessoa. Desce um degrau no primeiro erro grave ou em 3
correções grandes nas últimas 10 vezes.

## Checklist do Avançado

1. Cada falha virou teste e a bateria roda a cada troca?
2. Credenciais e permissões separadas por agente e projeto?
3. Livro de evidências ligando pedido, requisito, execução, validação e entrega?
4. Linha de base e medição aos 30, 60 e 90 dias?
5. Um teste tenta acessar o vizinho e é bloqueado?

Siga para a [Parte 3 — Enterprise global](03-enterprise-global.md).
