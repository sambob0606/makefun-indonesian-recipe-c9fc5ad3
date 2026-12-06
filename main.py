#!/usr/bin/env python3
"""Write one Indonesian recipe to /output/entry.txt (stdlib only)."""
import os

RECIPE = """Ayam Woku Belanga (Manado) - serves 4

Golden chicken in fiery turmeric sauce with lemongrass, lime leaf and kemangi: sour-bright and glossy over rice.

Ingredients: 800g chicken thighs, bone-in, cut in 8; 3 tbsp oil; 2 lemongrass stalks, bruised; 4 lime leaves; 2 bay leaves; 1 pandan leaf, knotted; 300ml water; 2 tomatoes, wedged; 1 tsp salt; 1 tsp sugar; 1 lime, juiced; 40g kemangi leaves. Paste: 8 shallots, 4 garlic cloves, 6 red bird chilies, 3 red chilies, 3cm turmeric, 3cm ginger, 4 candlenuts, blended smooth.

1. Heat oil on medium-high. Fry paste, lemongrass, lime, bay and pandan 5 minutes, stirring, until deep orange and oil beads at the edge.
2. Add chicken; turn 3 minutes to coat. Pour in water, salt and sugar. Simmer covered on low 20 minutes.
3. Add tomatoes; simmer uncovered 8 minutes until sauce thickens and chicken is tender, juices clear.
4. Off heat, stir in lime juice and kemangi. Rest 2 minutes. Serve with rice; spoon the glossy sauce over.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
