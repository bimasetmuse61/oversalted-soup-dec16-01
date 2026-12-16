"""Emit a short rescue plan for an oversalted pot of vegetable soup.

The plan is deterministic plain text: dilution does the real work, because
replacing salty broth with water and unsalted vegetables is the only
reliable way to lower the salt concentration in twenty minutes. Acid and
a little sweetness only balance what is left, so they come last and in
small, measured amounts a rushed cook cannot overshoot.
"""

import os

# Numbered steps with amounts and a time, then one line on why it works.
# Kept under the bounty's 120-word and 780-character gates, with the
# reserved broth as a safety valve if the soup swings too far the other way.
PLAN = (
    "1. Off the heat, ladle out one-third of the broth (about 1.3 litres "
    "from a 4-litre pot) into a jug; keep it for tomorrow's sauce.\n"
    "2. Add 1.3 litres kettle-hot water, 2 peeled potatoes in 1-cm dice, "
    "and 1 grated carrot. Simmer 12 minutes, until tender.\n"
    "3. Stir in 1 teaspoon sugar, 2 teaspoons lemon juice, black pepper, "
    "and chopped parsley; add no more salt. Taste; add reserved broth a "
    "spoonful at a time only if bland.\n"
    "4. Serve at once over unsalted rice or with plain bread, with a "
    "spoon of yogurt if you have it.\n"
    "Why it works: replacing salty broth with water and unsalted "
    "vegetables truly dilutes the salt; acid and sweetness balance what "
    "remains."
)


def write_entry() -> None:
    """Write the plan, plus a trailing newline, to the entry file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLAN + "\n")


if __name__ == "__main__":
    write_entry()
