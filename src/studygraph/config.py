
import os
from pathlib import Path
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass
class Settings:
    # LLM provider
    llm_provider: str = os.getenv("LLM_PROVIDER", "openai")
    llm_model: str = os.getenv("LLM_MODEL", "gpt-4o-mini")
    vision_model: str = os.getenv(
        "VISION_MODEL",
        os.getenv("LLM_MODEL", "gpt-4o-mini")
    )
    embedding_model: str = os.getenv(
    "EMBEDDING_MODEL",
    "amazon.titan-embed-text-v2:0"
)

    # API keys
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    gemini_api_key: str = (
        os.getenv("GEMINI_API_KEY")
        or os.getenv("GOOGLE_API_KEY", "")
    )

    # LadybugDB
    ladybug_db_path: Path = Path(
        os.getenv(
            "LADYBUG_DB_PATH",
            str(PROJECT_ROOT / "knowledge_graph.lbdb")
        )
    )
settings = Settings()