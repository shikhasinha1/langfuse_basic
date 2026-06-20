from dotenv import load_dotenv
from langfuse import Langfuse
import os
import time


def main():
    load_dotenv()

    public_key = os.environ.get("LANGFUSE_PUBLIC_KEY")
    secret_key = os.environ.get("LANGFUSE_SECRET_KEY")
    base_url = os.environ.get("LANGFUSE_BASE_URL")

    if not public_key or not secret_key:
        raise SystemExit("Missing LANGFUSE_PUBLIC_KEY or LANGFUSE_SECRET_KEY in environment.")

    print("Loaded LANGFUSE_PUBLIC_KEY and LANGFUSE_BASE_URL:", public_key, base_url)

    lf = Langfuse(debug=True)
    print("Langfuse client initialized. Tracing enabled:", getattr(lf, "_tracing_enabled", False))

    with lf.start_as_current_observation(
        name="test-log-span",
        as_type="span",
        input={"message": "test span input"},
        output={"message": "test span output"},
        metadata={"source": "langfuse_test.py"},
        status_message="Testing Langfuse logging",
    ) as span:
        span.score(
            name="span_relevance",
            value=1.0,
            data_type="NUMERIC",
            comment="Test score for span",
        )

        with lf.start_as_current_observation(
            name="test-generation",
            as_type="generation",
            model="gpt-4",
            input={"prompt": "Hello from Langfuse test"},
            output={"completion": "Hello from Langfuse!"},
            status_message="Test generation created",
        ) as generation:
            generation.score(
                name="generation_quality",
                value=0.75,
                data_type="NUMERIC",
                comment="Test score for generation",
            )

    print("Langfuse test completed. Waiting briefly for flush...")
    time.sleep(6)
    print("Done.")


if __name__ == "__main__":
    main()
