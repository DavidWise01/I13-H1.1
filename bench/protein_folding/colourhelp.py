"""COLOUR HELP v0 (2026-12-03): the one colour assignment for a chain. colours(seq, seed) gives each sticky bead R, G or B
(seeded, reproducible) and each plain bead P. usage: python3 colourhelp.py SEQ SEED"""
import random, sys
def colours(seq, seed):
    r = random.Random(seed)
    return "".join(r.choice("RGB") if c == "H" else "P" for c in seq)
if __name__ == "__main__":
    print(colours(sys.argv[1], int(sys.argv[2])))
