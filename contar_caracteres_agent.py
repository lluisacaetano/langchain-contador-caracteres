"""
Atividade: A Ferramenta de "Length"

O LLM é péssimo em contar letras (por causa da tokenização). Em vez de deixá-lo
adivinhar, criamos uma tool determinística que usa o len() do Python.

Requisitos:
    pip install langchain langchain-openai pydantic
    export OPENAI_API_KEY="sua-chave"

Execução:
    python contar_caracteres_agent.py
"""

from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# 1) Schema de entrada (tipagem forte + Pydantic = validação antes de executar)
# ---------------------------------------------------------------------------
class ContarCaracteresInput(BaseModel):
    texto: str = Field(..., description="A palavra ou frase a ser medida.")


# ---------------------------------------------------------------------------
# 2) A ferramenta. A Docstring é o que o LLM lê para saber QUANDO usar a tool.
# ---------------------------------------------------------------------------
@tool(args_schema=ContarCaracteresInput)
def contar_caracteres(texto: str) -> int:
    """Conta o número EXATO de caracteres (letras) de uma palavra ou frase.

    Use SEMPRE esta ferramenta quando precisar saber o comprimento de um texto,
    pois é mais confiável do que tentar contar manualmente.
    """
    return len(texto)


# ---------------------------------------------------------------------------
# 3) Modelo + Prompt (com o placeholder obrigatório {agent_scratchpad})
# ---------------------------------------------------------------------------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Você é um assistente preciso. Use as ferramentas disponíveis "
                   "para tarefas de contagem; nunca tente adivinhar o resultado."),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ]
)

# ---------------------------------------------------------------------------
# 4) Agente + Executor (verbose=True para evitar o efeito "caixa preta")
# ---------------------------------------------------------------------------
tools = [contar_caracteres]
agent = create_tool_calling_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=10)


if __name__ == "__main__":
    pergunta = (
        "Quantas letras tem a palavra 'paralelepípedo' e quantas tem "
        "'inconstitucionalissimamente'? Qual a soma das duas?"
    )
    resultado = executor.invoke({"input": pergunta})
    print("\n=== RESPOSTA FINAL ===")
    print(resultado["output"])
