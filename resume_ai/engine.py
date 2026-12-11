"""LlamaIndex document loading, indexing, and query helpers."""
from functools import lru_cache
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI

from .config import OPENAI_API_KEY, OPENAI_MODEL, RESUME_DIR, validate_configuration


def build_query_engine(similarity_top_k: int = 100):
    """Load resumes from the configured folder and build a LlamaIndex query engine."""
    validate_configuration()
    Settings.llm = OpenAI(model=OPENAI_MODEL, api_key=OPENAI_API_KEY)
    Settings.embed_model = OpenAIEmbedding(api_key=OPENAI_API_KEY)

    documents = SimpleDirectoryReader(
        input_dir=str(RESUME_DIR), recursive=True
    ).load_data()
    if not documents:
        raise RuntimeError(f"No readable resume documents found in {RESUME_DIR}")

    index = VectorStoreIndex.from_documents(documents)
    return index.as_query_engine(similarity_top_k=similarity_top_k)


@lru_cache(maxsize=1)
def get_query_engine():
    """Build the default query engine once per application process."""
    return build_query_engine()


def get_results(query_string: str) -> str:
    """Run a natural-language query against the indexed resume documents."""
    if not query_string or not query_string.strip():
        raise ValueError("The query must not be empty.")
    response = get_query_engine().query(query_string.strip())
    return str(response.response)
