# governanca-ia — gobernanza de sistemas y agentes de IA en 3 niveles

[![governanca-ia](guia/assets/banner-es.jpg)](https://inematds.github.io/governanca-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Hoy tu agente puede enviar, publicar, pagar o borrar sin que nadie haya decidido que puede hacerlo. Con este kit, solo
hace por su cuenta lo que alguien autorizó y deja evidencia de lo que hizo. Es un método general para cualquier empresa
y herramienta (Claude, Codex, modelos abiertos, n8n o la que uses), dividido en tres partes:

- **Básico:** inventario de agentes con un responsable, **escala de riesgo R1–R5** separada del nivel de autonomía
  AL1–AL6, ficha de política, criterio de aceptación, registro y botón de apagado.
- **Avanzado:** evaluaciones de regresión (cada falla se convierte en una prueba y la nueva versión solo se promueve si
  no empeora el desempeño), registro de evidencias, aislamiento entre proyectos y clientes, y medición del valor a los
  30, 60 y 90 días.
- **Enterprise global:** sistema de gestión de IA (NIST AI RMF, ISO/IEC 42001), mapa de leyes por país (AI Act, LGPD,
  PL 2338, EE. UU., China, Reino Unido), riesgos de los agentes (OWASP), portafolio de modelos intercambiables,
  residencia de datos y respuesta a incidentes.

El kit está escrito en Python 3 y funciona sin dependencias ni conexión a internet. La guía está disponible en
portugués, inglés y español. En el kit, la escala, la clasificación de riesgo, la matriz, la lista de verificación de aislamiento y el diagnóstico
de madurez también están disponibles en inglés y español. Los demás comandos responden en portugués.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/governanca-ia/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=Pqq6Ec6VAlU

🎬 Vídeo: https://www.youtube.com/watch?v=5Aln8R7CsEA

Construir desde cero: [PT](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Solicitud para pegar en tu IA

```text
Usa el kit governanca-ia (https://github.com/inematds/governanca-ia) para gestionar la gobernanza de los agentes y las automatizaciones de mi empresa. Primero pregúntame qué agentes existen, qué hace cada uno, quién es el responsable de negocio de cada uno y qué herramientas usan. Después: (1) clasifica cada acción en la escala R1–R5 (R1 lectura, R2 generación local, R3 modificación de un sistema, R4 publicación/envío/datos de clientes, R5 pago/eliminación/acción irreversible) y, según el nivel de autonomía AL1–AL6 de cada agente, indica qué ejecuta por su cuenta y qué prepara para solicitar aprobación (R5 nunca por su cuenta); (2) completa una ficha de política por agente con el formato de modelos/politica-agente.json; (3) dime en qué nivel estoy (Básico, Avanzado o Enterprise global) y cuáles son las 3 próximas acciones. Si puedes ejecutar programas aquí, descarga el kit y verifica con: python3 -m kit politica <ficha.json> y python3 -m kit maturidade. Mi empresa es:
```

## Las 3 partes

| Parte | Para quién | Documento | Comandos |
|---|---|---|---|
| 1. Básico | 1 a 20 agentes, un equipo | [docs/01-basico.md](docs/01-basico.md) | `regua`, `risco`, `matriz`, `politica`, `maturidade` |
| 2. Avanzado | decenas de agentes, varios clientes | [docs/02-avancado.md](docs/02-avancado.md) | `evals`, `evidencias`, `isolamento`, `valor` |
| 3. Enterprise global | varios países, proveedores y leyes | [docs/03-enterprise-global.md](docs/03-enterprise-global.md) | `jurisdicao` |

## La escala de riesgo

| Riesgo | Ejemplo | Control mínimo |
|---|---|---|
| R1 | buscar información, leer un documento público | el agente ejecuta la acción por su cuenta y la registra |
| R2 | generar un borrador o un archivo local | el agente ejecuta la acción y una comprobación automática verifica el resultado |
| R3 | modificar código, configuración o una base de datos | pruebas previas y un plan de reversión listo |
| R4 | publicar, enviar a un destinatario externo, manejar datos de clientes | permiso específico, credencial propia, evidencia |
| R5 | pagar, borrar, realizar una acción irreversible | aprobación previa de una persona designada, cada vez |

Un agente AL5 (que opera por su cuenta) puede tener permiso solo para R1 y R2. La autonomía indica cuánto puede hacer sin
tu intervención. El riesgo indica qué tan graves pueden ser las consecuencias si algo sale mal.

## Comandos

| comando | qué hace |
|---|---|
| `regua` | muestra la escala R1–R5 con el control de cada riesgo (`--lingua en/es`) |
| `risco "<acción>" [--al N]` | clasifica la acción e indica si el agente la ejecuta, la ejecuta y verifica, o la prepara y solicita aprobación |
| `matriz` | muestra la tabla AL1–AL6 × R1–R5. Las opciones `--tem-evals --tem-reversao --permissao` muestran qué permite cada control |
| `politica <ficha.json>` | revisa la ficha de política de un agente, le asigna una calificación de 0–10 e indica qué falta |
| `evals rodar` / `evals portao` | ejecuta la batería de pruebas y decide si la nueva versión se puede promover (cero fallas críticas, cero regresiones y cumplimiento de la meta) |
| `evidencias add` / `conferir` | mantiene un registro de evidencias con una cadena de hashes y detecta entregas sin validar y líneas alteradas |
| `isolamento` | detecta accesos entre proyectos sin permiso y credenciales compartidas (`--checklist`) |
| `valor <archivo.json>` | compara la línea de base con los resultados a los 30/60/90 días en horas ahorradas, costo por entrega aceptada, errores y ROI |
| `maturidade` | hace 15 preguntas para determinar en qué nivel estás (Básico, Avanzado, Enterprise global) e indicar las 3 próximas acciones |
| `jurisdicao --paises UE,BR,EUA` | muestra un mapa de leyes y normas por país con la fuente y la fecha de consulta (`--normas`) |

## Cuánto cuesta

La guía y el kit son gratuitos, y el programa funciona en tu computadora sin cobrar por uso. Solo gastas si le pides ayuda a una IA, como Claude Code o Codex: en ese caso cuenta el límite de tu suscripción. Revisa el precio en el sitio oficial. Puedes hacer todo a mano, sin IA.

- **🧠 IA:** Opcional. Hace preguntas sobre tus agentes, clasifica las acciones, llena las fichas y sugiere los próximos pasos. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Escala de riesgo, puntaje de la ficha, pruebas, evidencias, separación entre clientes, cálculo del valor y mapa de leyes. Funciona con Python 3, sin internet y sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a decidir qué puede hacer cada agente de IA por su cuenta, ver qué falta por controlar y guardar la evidencia de lo que se hizo. Para eso, recibes lo siguiente:

**Las herramientas principales**

- **[Escala de riesgo R1 a R5](kit/risco.py)**: clasifica la acción que describes y te dice si el agente puede ejecutarla por su cuenta o si debe pedir aprobación.
- **[Ficha de reglas y verificador](modelos/politica-agente.json)**: registra quién es responsable de cada agente, cuáles son sus límites y cómo desactivarlo. El verificador le da a la ficha una calificación de 0 a 10 y señala lo que falta.
- **[Diagnóstico de madurez](kit/maturidade.py)**: te hace 15 preguntas de sí o no, te muestra tu nivel y te sugiere hasta 3 acciones para avanzar.
- **[Prueba de regresión antes de cambiar de versión](kit/evals.py)**: compara las respuestas guardadas de la versión anterior con las de la nueva y te dice si puedes poner en uso la nueva versión o si da peores resultados.
- **[Libro de evidencias](kit/evidencias.py)**: deja constancia de cada paso, desde la solicitud hasta la entrega, y señala si se modificó alguna línea del registro o si hubo una entrega sin validar.
- **[Separación entre clientes](kit/isolamento.py)**: revisa el registro de accesos que exportas y señala si hubo accesos sin permiso o si se usó la misma clave en más de un proyecto.
- **[Medición del valor](kit/valor.py)**: calcula las horas ahorradas, el costo, los errores y el retorno a los 30, 60 y 90 días con los datos que ingresas.
- **[Mapa de leyes por país](kit/dados/jurisdicoes.json)**: enumera leyes y normas de la Unión Europea, Brasil, Estados Unidos, China y el Reino Unido, con sus fuentes y fechas. No constituye un dictamen jurídico.

**Qué más incluye**

- **[Método en 3 partes](docs/)**: explica qué hacer en Básico, Avanzado y Enterprise global, con 5 preguntas para comprobar si completaste cada nivel.
- **[Playbook paso a paso](PLAYBOOK.es.md)**: te guía desde una carpeta vacía hasta tu primer agente con reglas y controles, con instrucciones listas para darle a la IA y una revisión semanal.
- **[Ejemplo de la empresa Atlas](exemplos/atlas/)**: muestra las fichas, los casos de prueba, las evidencias, los registros de acceso y los resultados de la medición del valor de una empresa ficticia, con cifras inventadas.
- **[Pruebas del kit](tests/test_kit.py)**: comprueba que las funciones del programa den los resultados esperados en tu computadora.

## El proceso, de principio a fin

🧠 = tú · ⚙️ = script del kit (sin IA ni conexión a internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/governanca-ia && cd governanca-ia` | 🧠 o 🤖 |
| 2 | Ejecutar las pruebas | `python3 -m unittest discover -s tests -t .` → `Ran 31 tests … OK` | ⚙️ |
| 3 | Identificar tu nivel | `python3 -m kit maturidade` (15 preguntas de sí o no) | 🧠 + ⚙️ |
| 4 | Hacer el inventario | una línea por agente con su función, responsable de negocio, AL y herramientas | 🧠 o 🤖 |
| 5 | Clasificar las acciones | `python3 -m kit risco "<acción>" --al <N>` para cada herramienta | ⚙️ |
| 6 | Completar la ficha de política | copiar `modelos/politica-agente.json`, completar la ficha y ejecutar `python3 -m kit politica <ficha>` hasta que se apruebe | 🧠 + ⚙️ |
| 7 | Ejecutar la batería de evaluaciones | convertir cada falla en un caso en `casos.json` y ejecutar `python3 -m kit evals portao` con cada cambio | 🧠 + ⚙️ |
| 8 | Registrar evidencias | ejecutar `python3 -m kit evidencias add …` en cada etapa y `conferir` antes de entregar | ⚙️ |
| 9 | Verificar el aislamiento | exportar el registro de accesos y ejecutar `python3 -m kit isolamento --registro …` | ⚙️ |
| 10 | Medir el valor | establecer primero la línea de base y ejecutar `python3 -m kit valor` a los 30, 60 y 90 días | 🧠 + ⚙️ |
| 11 | Consultar el mapa de leyes (enterprise) | ejecutar `python3 -m kit jurisdicao --paises <países donde operas> --normas` y verificar las fuentes | 🧠 |
| 12 | Revisar | cada trimestre, revisar el inventario, la escala, las evaluaciones y los indicadores, y volver a ejecutar `maturidade` | 🧠 |

## Contenido

| carpeta | contenido |
|---|---|
| `kit/` | el programa (Python 3, sin dependencias) |
| `kit/dados/jurisdicoes.json` | el mapa de leyes y normas, con la fuente y la fecha de consulta |
| `docs/` | las 3 partes del kit (Básico, Avanzado y Enterprise global) |
| `modelos/politica-agente.json` | ficha de política para copiar |
| `exemplos/atlas/` | empresa ficticia con una política adecuada y otra deficiente, 12 casos de evaluación, dos versiones, evidencias, accesos y medición del valor |
| `PLAYBOOK.es.md` | desde una carpeta vacía hasta el primer agente con reglas de gobernanza |

## Precauciones

- El mapa de leyes se consultó el 20/12/2026 y sirve como punto de partida para el estudio. Verifica la fuente y la fecha y consulta a un profesional si necesitas asesoría jurídica.
- Atlas y las cifras del ejemplo son ficticias. El ROI del kit se calcula con tus propios supuestos.
- La escala de autonomía AL1–AL5 proviene del kit [Niveles de autonomía](https://inematds.github.io/niveis-autonomia/guia/)
  y el AL6 proviene de [Control AL6](https://github.com/inematds/controle-al6).

## Pruebas

```bash
python3 -m unittest discover -s tests -t .
```

Proyectos y cursos gratuitos: https://inema.club · Licencia MIT.