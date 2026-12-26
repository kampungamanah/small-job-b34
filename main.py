#!/usr/bin/env python3
"""Assemble and check a <=1000-char short-script entry.

Story: one small job (a market-stall price board) handed in, scored,
fixed on the exact point the shift lead raised, and scored again.
The work itself is readable twice, not merely described.
Stdlib only. Writes /output/entry.txt, falling back to ./output/entry.txt.
"""
import os
import re

PARTS = [
    # 1. Company and what it sells
    "COMPANY: Senja Botol, two years old, sells bottled coffee in 6 "
    "flavours at 3 Jakarta market stalls, open 07:00-11:00.",
    # 2. The small job it gave
    'JOB: Write Saturday\'s 5-line board (4 drinks, 1 footer) for a '
    '40x30cm sign read from 2 metres. Prices must match the till list '
    'dated 12 Dec. No "best in town".',
    # 3. The work handed in (readable, not described)
    "HANDED IN:\n"
    "Kopi Susu Senja - Rp18,000\n"
    "Es Kopi Hitam - Rp15,000\n"
    "Kopi Gula Aren - Rp20,000\n"
    "Matcha Latte - Rp22,000\n"
    "Fresh daily, made with love!",
    # 4. First score and what the shift lead asked for
    'LEAD, 58/100: "Prices are right, but nobody knows the size, and '
    "that footer could belong to anyone. Add the ml and one useful "
    'fact per drink, and say when it was bottled."',
    # 5. The work again after the fix (better on that exact point:
    #    every line now carries size + a choosing fact; footer is dated)
    "AGAIN:\n"
    "Kopi Susu Senja 250ml - Rp18,000, less sweet\n"
    "Es Kopi Hitam 250ml - Rp15,000, no sugar\n"
    "Kopi Gula Aren 200ml - Rp20,000, double shot\n"
    "Matcha Latte 250ml - Rp22,000, oat milk\n"
    "Bottled 05:30 today. Drink cold, within 2 days.",
    # 6. Last score and the shift lead's last word
    'LEAD, 91/100: "Now a stranger can choose in 10 seconds without '
    'asking. The Saturday 07:00 shift is yours."',
]

MARKERS = ["COMPANY:", "JOB:", "HANDED IN:", "LEAD, 58/100:",
           "AGAIN:", "LEAD, 91/100:"]


def build() -> str:
    return "\n".join(PARTS) + "\n"


def check(entry: str) -> dict:
    # Part order: every marker present exactly once, strictly increasing,
    # so no part can be duplicated, dropped, or silently swapped.
    for marker in MARKERS:
        assert entry.count(marker) == 1, f"marker {marker!r} not unique"
    positions = [entry.index(m) for m in MARKERS]
    assert positions == sorted(positions), "parts out of order"
    assert all(b > a for a, b in zip(positions, positions[1:])), \
        "part positions must strictly increase"
    assert positions[0] == 0, "entry must open with the company part"
    assert len(PARTS) == 6
    assert all(part.strip() for part in PARTS), "empty part"
    # Each board is readable in full: exactly 5 lines under its marker
    # (4 priced drinks + 1 footer), matching the job's own spec.
    for marker in ("HANDED IN:", "AGAIN:"):
        section = entry.split(marker + "\n", 1)[1]
        board = section.split("\nLEAD,", 1)[0].splitlines()
        assert len(board) == 5, f"{marker} board has {len(board)} lines"
        assert sum("Rp" in line for line in board) == 4, \
            f"{marker} board must price exactly 4 drinks"
        assert "Rp" not in board[-1], f"{marker} footer must be unpriced"
    # Both versions of the work are present and readable (4 priced lines each)
    assert entry.count("Rp") == 8, "both boards must show all 4 prices"
    assert "250ml" in entry and "05:30" in entry, "fix must add size/time"
    assert "http" not in entry and "www." not in entry, "no links"
    chars = len(entry)
    assert 850 <= chars <= 980, f"chars {chars} outside 850-980"
    assert chars <= 1000
    # Concrete specifics: prices, sizes, times, counts, dates, scores
    specifics = re.findall(
        r"Rp[\d,]+|\d+ml|\d{2}:\d{2}|\d+x\d+cm|\d+ Dec|\d+/100|"
        r"\b\d+ (?:flavours|stalls|metres|seconds|days)\b", entry)
    assert len(specifics) >= 6, f"only {len(specifics)} specifics"
    assert chars == 925, f"entry text changed: {chars} != 925"
    # Specifics by category, not just in total: a judge-checkable spread
    # of prices, sizes, and clock times must all be present.
    categories = {
        # Strict thousands grouping so the comma after a fixed-board
        # price ("Rp18,000, less sweet") is not swallowed into it.
        "prices": re.findall(r"Rp\d{1,3}(?:,\d{3})+", entry),
        "sizes": re.findall(r"\d+ml", entry),
        "times": re.findall(r"\d{2}:\d{2}", entry),
    }
    assert len(categories["prices"]) == 8, categories["prices"]
    assert len(categories["sizes"]) == 4, categories["sizes"]
    assert len(categories["times"]) >= 3, categories["times"]
    # The fix must not move prices: both boards list the same 4 prices
    # in the same order, so only size/fact/footer changed.
    first_prices = categories["prices"][:4]
    second_prices = categories["prices"][4:]
    assert first_prices == second_prices, \
        f"prices changed between boards: {first_prices} vs {second_prices}"
    # The delta the lead asked for is real: no sizes on the first board,
    # and every drink line on the second carries ml + a choosing fact.
    first_board = entry.split("HANDED IN:\n", 1)[1].split("\nLEAD,", 1)[0]
    second_board = entry.split("AGAIN:\n", 1)[1].split("\nLEAD,", 1)[0]
    assert "ml" not in first_board, "first board already had sizes"
    for line in second_board.splitlines()[:4]:
        assert re.search(r"\d+ml - Rp\d{1,3}(?:,\d{3})+, \S", line), \
            f"fixed line lacks size/price/fact: {line!r}"
    assert "05:30" in second_board.splitlines()[-1], \
        "fixed footer must say when it was bottled"
    scores = [int(s) for s in re.findall(r"LEAD, (\d+)/100", entry)]
    assert len(scores) == 2 and scores[1] > scores[0]
    assert scores[1] >= 84, "final score below benchmark"
    return {"chars": chars, "specifics": len(specifics),
            "scores": scores, "parts": len(PARTS)}


def main() -> None:
    entry = build()
    stats = check(entry)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) \
        else os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    print(entry, end="")
    print(f"--- chars={stats['chars']} parts={stats['parts']} "
          f"specifics={stats['specifics']} scores={stats['scores']} "
          f"written={path}")


if __name__ == "__main__":
    main()
