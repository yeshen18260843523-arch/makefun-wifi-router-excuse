"""A router confesses, heroically, to sabotaging one very awkward call.

The joke: the router is not broken at all. It heard the boss deploy the
dreaded phrase "per my last email", panicked on its owner's behalf, and
staged a fake reboot as an act of mercy. The dropped call was a rescue.
"""

from pathlib import Path

# The router's alibi, delivered in its own smug first-person voice.
ROUTER_ALIBI = (
    "Sorry — when your boss said 'per my last email,' I panicked, "
    "faked a reboot, and dropped the call to save you. You're welcome."
)

CHARACTER_BUDGET = 160
OUTPUT_PATH = Path("/output/entry.txt")


def audit_alibi(alibi: str) -> str:
    """Reject any excuse that rambles, wraps, or forgets to be smug."""
    if "\n" in alibi or "\r" in alibi:
        raise ValueError("A router excuse must fit on exactly one line.")
    if len(alibi) > CHARACTER_BUDGET:
        raise ValueError(
            f"Alibi runs {len(alibi)} characters; budget is {CHARACTER_BUDGET}."
        )
    if not alibi.strip():
        raise ValueError("Silence is not an excuse, even for hardware.")
    if alibi != alibi.strip():
        raise ValueError("No trailing static: trim the excuse before speaking.")
    return alibi


def deliver_alibi(alibi: str, destination: Path = OUTPUT_PATH) -> Path:
    """Write the vetted one-liner where the contest expects to find it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(alibi + "\n", encoding="utf-8")
    return destination


def main() -> None:
    vetted = audit_alibi(ROUTER_ALIBI)
    deliver_alibi(vetted)
    print(vetted)


if __name__ == "__main__":
    main()
