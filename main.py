"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""

import os

CARD = """1 A.M. SARDINE PASTA, FIRECRACKER CRUMBS
Serves 1 · 12 min · one pot, one pan

YOU NEED
80g spaghetti · 1 tsp salt
1 tin sardines in oil (100g), oil saved
1 slice stale bread (30g), torn pea-size
2 garlic cloves, sliced thin
1/2 tsp chilli flakes, divided
1 tsp vinegar or lemon juice
1/4 tsp black pepper

METHOD
1. Boil pasta in 1L water + salt, 1 min shy of packet time. Save 150ml pasta water; drain.
2. Meanwhile, medium skillet: 1 tbsp sardine oil, crumbs, half the chilli. Fry 2-3 min till deep gold. Plate them.
3. Same pan, low: garlic 30 sec, pale not brown. Sardines + rest of chilli; break into big flakes, warm 1 min.
4. Pasta in + 80ml pasta water. Toss on high 60-90 sec till glossy; splash more water if clumping.
5. Off heat: vinegar, pepper. Taste before salting — sardines bring plenty. Crumbs on top, eat now.

PRO TIP
Crumbs stay separate till the plate: crisp on silky is the trick. Vinegar off heat cuts fishiness, undulled.
"""


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)  # gate: 1-1000 chars
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(CARD)
    except OSError:
        # Local dry-runs may not be able to create /output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(CARD)


if __name__ == "__main__":
    main()
