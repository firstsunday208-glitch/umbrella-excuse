from pathlib import Path

EXCUSE = (
    "My umbrella quit mid-storm, citing irreconcilable differences "
    "with the rain and leaving me to negotiate the puddles alone."
)

def main() -> None:
    """Write the one-sentence excuse where the harness reads it."""
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")

if __name__ == "__main__":
    main()
