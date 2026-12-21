"""One committed call, twelve months out."""
import os
from string import Template

CALL = Template("$winner wins the next 12 months: $loser must $burden, "
                "while $winner only has to $virtue.")


def build_call():
    return CALL.substitute(
        winner="Bitcoin",
        loser="AI stocks",
        burden="re-earn their hype every single quarter",
        virtue="survive being doubted",
    )


def main():
    line = build_call()
    assert 0 < len(line) <= 180, len(line)
    print(line)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR"))
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
