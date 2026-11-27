# Repository Guidelines

## Estrutura do projeto

`app.py` contém a interface Streamlit; `src/analise.py`, a limpeza, os indicadores e os gráficos; e `src/agente.py`, o agente e suas ferramentas. `scripts/gerar_dataset.py` gera dados sintéticos, `transacoes.csv` é o dataset de exemplo e `tests/` contém os testes.

## Desenvolvimento e execução

- `python -m venv .venv` cria o ambiente virtual; ative-o antes de instalar dependências.
- `python -m pip install -r requirements.txt` instala as dependências.
- `python -m streamlit run app.py --server.address 127.0.0.1` inicia a aplicação localmente. No Linux ou macOS, `./iniciar.sh` também prepara o ambiente e inicia o app; no Windows, use `iniciar.bat`.
- `python scripts/gerar_dataset.py` regenera o dataset; confira o impacto sobre `transacoes.csv` antes de executá-lo.

## Estilo e organização

Use quatro espaços de indentação e siga o estilo Python dos módulos existentes: funções e variáveis em `snake_case`, nomes de funções e variáveis em inglês e responsabilidades separadas entre interface, análise e agente. Reutilize as funções de `src/analise.py` nos indicadores e ferramentas. Não há configuração de formatador ou linter no projeto.

## Validação

Execute `python -m unittest discover -v` e valide na aplicação os indicadores e gráficos afetados. Os testes usam `unittest`; não há meta de cobertura configurada.

## Configuração e privacidade

Copie `.env.example` para `.env` e configure `OPENROUTER_API_KEY` e, se necessário, `OPENROUTER_MODEL`. Nunca inclua chaves ou dados pessoais em commits ou relatos de erros. O OpenRouter recebe perguntas, histórico enviado e resultados das ferramentas: use dados fictícios.

## Contribuições

Descreva o problema e a solução no pull request, informe como validou a mudança e inclua capturas de tela quando alterar a interface. Vincule a issue correspondente quando existir. Para reportar erros, inclua passos de reprodução, versão do Python e mensagem de erro sem informações sensíveis.
