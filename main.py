#!/usr/bin/env python3
"""Save the Oversalted Soup: write a 120-word rescue plan to entry.txt."""

import os
import tempfile

PLAN = (
    "1. Ladle 1 litre of broth (about a third) into a jug; freeze it later "
    "as seasoned stock, so nothing is wasted.\n"
    "2. Add 1 litre hot water, 2 potatoes in 1cm cubes, 1 chopped onion "
    "and 100g frozen peas; simmer 12 minutes, until potato is tender.\n"
    "3. Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar, "
    "2 tablespoons olive oil and black pepper. Taste; add "
    "another 250ml hot water if still sharp.\n"
    "4. Serve at once with unsalted bread and a spoonful of plain "
    "yoghurt or cream per bowl.\n"
    "Why it works: removing salty broth and replacing it with unsalted "
    "liquid and vegetables dilutes the salt; acid, sugar and fat "
    "rebalance the flavour."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 780 characters;
    # the brief also caps the plan at 120 words.
    assert 1 <= len(PLAN) <= 780, f"plan is {len(PLAN)} characters, gate is 1-780"
    assert len(PLAN.split()) <= 120, f"plan is {len(PLAN.split())} words, cap is 120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(PLAN)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


if __name__ == "__main__":
    main()
