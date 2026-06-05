import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

# Modelo OpenAI usado por todos los agentes
_MODELO = "gpt-4o-mini"


def crear_llm(temperature: float = 0.3) -> LLM:
    """Crea y retorna la instancia del LLM (GPT-4o Mini vía OpenAI)."""
    return LLM(
        model=_MODELO,
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=temperature,
        max_tokens=4096,
    )
