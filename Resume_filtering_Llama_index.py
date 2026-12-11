"""Resume filtering and screening workflow (converted from the original notebook)."""
import argparse
import logging

from resume_ai.engine import build_query_engine
from resume_ai.prompts import SCREENING_PROMPTS

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
LOGGER = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Search and screen resumes using the original LlamaIndex workflow."
    )
    parser.add_argument(
        "--prompt", choices=SCREENING_PROMPTS.keys(),
        help="Run one of the converted original screening questions."
    )
    parser.add_argument(
        "--query", help="Run a custom natural-language query against the resumes."
    )
    parser.add_argument(
        "--list-prompts", action="store_true", help="List available screening questions."
    )
    args = parser.parse_args()

    if args.list_prompts:
        for key, prompt in SCREENING_PROMPTS.items():
            print(f"{key}: {prompt}")
        return

    query = args.query if args.query else SCREENING_PROMPTS.get(args.prompt)
    if not query:
        parser.error("Provide --query, --prompt, or --list-prompts.")

    try:
        LOGGER.info("Loading resumes and building the index...")
        query_engine = build_query_engine(similarity_top_k=100)
        response = query_engine.query(query)
        print("\
Screening result\
----------------")
        print(response.response)
    except Exception as exc:
        LOGGER.exception("Resume screening failed")
        raise SystemExit(f"Unable to complete resume screening: {exc}") from exc


if __name__ == "__main__":
    main()
