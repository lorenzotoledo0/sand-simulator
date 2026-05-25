import random

# (hex, peso) — quanto maior o peso, mais frequente a cor
SAND_PALETTE = [
    ("#C2B280", 30),  # base — dominante
    ("#D2C496", 18),  # clara 1
    ("#E1D6B0", 10),  # clara 2
    ("#EEE6CD",  4),  # clara 3 — rara
    ("#AA9A6C", 16),  # escura 1
    ("#918258",  8),  # escura 2
    ("#786C48",  3),  # escura 3 — rara
    ("#CCAA78", 12),  # quente 1
    ("#D6A06E",  6),  # quente 2
    ("#B4B28C",  8),  # fria 1
    ("#A8AC96",  4),  # fria 2 — rara
]

_colors  = [c for c, _ in SAND_PALETTE]
_weights = [w for _, w in SAND_PALETTE]
 
 
def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def get_sand_color():
    """Retorna uma tupla RGB sorteada com distribuição ponderada."""
    chosen = random.choices(_colors, weights=_weights, k=1)[0]
    return hex_to_rgb(chosen)