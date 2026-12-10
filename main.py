"""The jacket warning and the arrival text, in one mom voice.

Every family has a sentence that plays on loop, and in
this house it always arrived in two parts at the front
door: first the jacket, because the weather outside was
personally out to get us, and then the arrival text,
because silence after leaving was treated as an emergency.
The line staged here keeps both halves exactly the way
they were delivered, down to the capital letters she
would use when texting the reminder a second time. The
specifics are what make it hers and nobody else's: the
jacket as medicine, the deadline of one second for the
text, and the escalation straight to a sister and the
police if that second ever slipped past unanswered.
"""

from pathlib import Path

ENTRY = "Take a jacket — you'll catch your death out there — and text me THE SECOND you arrive, not an hour later, THE SECOND, or I'm phoning your sister and the police."


def doorstep_ritual_score(text: str) -> int:
    """Score how completely the line stages the doorstep ritual.

    The helper looks for the signals that turn a generic
    motherly warning into this particular mother's refrain:
    the jacket order, the catching-your-death forecast, the
    arrival text demanded in capital letters, the rejected
    one-hour delay, and the double escalation to a sister
    and the police. All five must fire, so a soft line about
    mothers caring in general can never pass this gate.
    """
    lowered = text.lower()
    signals = {
        "jacket": "take a jacket" in lowered,
        "forecast": "catch your death" in lowered,
        "deadline": "the second you arrive" in lowered,
        "delay": "not an hour later" in lowered,
        "escalation": "your sister and the police" in lowered,
    }
    return sum(1 for hit in signals.values() if hit)


def refrain_holds(text: str) -> bool:
    """Return True only for a single line that keeps the whole refrain."""
    if "\n" in text or len(text) > 200:
        return False
    if doorstep_ritual_score(text) != 5:
        return False
    # The warning and the text demand must both survive in one breath,
    # because a mom line missing either half is only half a refrain.
    return "jacket" in text.lower() and "text me" in text.lower()


def main() -> None:
    assert refrain_holds(ENTRY), "refrain is off-topic or incomplete"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
