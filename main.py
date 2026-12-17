import os

ENTRY = """Velvet Café Simmer: Vanilla, Cracked Coffee & Cardamom

You need: 750 ml water, 30 g whole coffee beans lightly cracked (not ground: bitter), 1 vanilla pod split and scraped (pod and seeds), 1 tbsp brown sugar, 2 orange-peel strips (5 cm, pith trimmed), 1 crushed green cardamom pod, 1 tsp cocoa.

1. Put all in a 1-litre pan; bring just to a boil, then lowest simmer, lid ajar.
2. Simmer 20 minutes; top up with hot water below half. Never boil dry; switch off if you leave.
3. Reuse once: add 250 ml water, simmer 15 minutes, discard. Do not store.

Scent: in 10 minutes the room fills with espresso folded into creamy vanilla - neither leads - over a caramel-orange glow, cardamom bright on top, never sweet-shop heavy. Lasts while simmering, ~1 hour after. Room scent only: never on skin.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
