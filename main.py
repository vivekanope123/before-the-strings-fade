"""Before the Strings Fade: the song that never left the loop.

Gate: /output/entry.txt, UTF-8, 1-200 characters, one line.
Judge order from RULES.txt: a real, specific song kept on repeat
in headphones with a concrete replay detail first, then a detail
only a repeat listener would know, instant relatability, an
honest unadorned voice, and compact clean wording. Drafts are
scored in exactly that order; the winner restarts the track
before its closing strings can fade, on a night bus, three
summers running.
"""
import os

# (text, on_subject, repeat_detail, relatable, honest, compact)
DRAFTS = [
    (
        "'Pink + White' by Frank Ocean — three summers of night "
        "buses, and I still restart it before the strings fade "
        "because the last twenty seconds feel like the window "
        "fog clearing.",
        5, 5, 4, 5, 4,
    ),
    (
        "'Dreams' by Fleetwood Mac: I loop the 'thunder only "
        "happens when it's raining' line on every rainy bus "
        "ride home, three winters running, and still miss my "
        "stop.",
        5, 4, 5, 5, 4,
    ),
    (
        "'Holocene' by Bon Iver, on repeat every December "
        "train ride since 2019 — I wait for the falsetto to "
        "crack on 'and at once I knew' and then start it over.",
        5, 5, 3, 5, 4,
    ),
    (
        "'Fast Car' by Tracy Chapman: four years of dishwashing "
        "shifts, replayed for the moment the drums finally "
        "arrive and the whole kitchen speeds up.",
        5, 4, 4, 5, 5,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)
LIMIT = 200  # the sealed gate: 1..200 UTF-8 characters


def score(draft):
    return sum(w * s for w, s in zip(WEIGHTS, draft[1:]))


def chosen_text():
    # Every draft must clear the gate before it can win, so a
    # future edit can never promote an invalid line.
    valid = [d for d in DRAFTS
             if 1 <= len(d[0]) <= LIMIT and "\n" not in d[0]
             and d[0].strip()]
    assert valid, "no draft clears the gate"
    ranked = sorted(valid, key=lambda d: (score(d), -len(d[0])),
                    reverse=True)
    return ranked[0][0]


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
