# Atividade: A Ferramenta de "Length"

O LLM é péssimo em contar letras em palavras (por causa da tokenização). Esta
atividade cria uma *tool* determinística em LangChain que usa o `len()` do Python
para garantir a contagem exata.

## Conteúdo
- `contar_caracteres_agent.py` — tool `contar_caracteres` + agente + AgentExecutor (verbose).
- `requirements.txt` — dependências.

## Como executar
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="sua-chave"
python3 contar_caracteres_agent.py
```

## Pergunta feita ao agente
> Quantas letras tem a palavra 'paralelepípedo' e quantas tem
> 'inconstitucionalissimamente'? Qual a soma das duas?

## Resultado esperado (validado com len())
| Palavra | Letras |
|---|---|
| paralelepípedo | 14 |
| inconstitucionalissimamente | 27 |
| **Soma** | **41** |

## Prova (log do verbose=True)
O `verbose=True` exibe o ciclo ReAct chamando a ferramenta duas vezes, provando
que o agente USOU a tool em vez de adivinhar:

```
> Entering new AgentExecutor chain...
Invoking: `contar_caracteres` with `{'texto': 'paralelepípedo'}`
14
Invoking: `contar_caracteres` with `{'texto': 'inconstitucionalissimamente'}`
27
A palavra 'paralelepípedo' tem 14 letras e 'inconstitucionalissimamente'
tem 27 letras. A soma das duas é 41.
> Finished chain.
```

## Conceitos aplicados
- `@tool` + Docstring → o LLM lê a descrição para decidir quando usar a função.
- Pydantic → valida que o argumento chega como `str` antes da execução.
- `{agent_scratchpad}` → acumula pensamentos/ações entre iterações.
- `verbose=True` → expõe Thought/Action/Observation (anti-"caixa preta").
- `max_iterations=10` → trava contra loop infinito.
