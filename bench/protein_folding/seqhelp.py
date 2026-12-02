# One place every ad gets its random H/P chains from (fix 3.1, after the same per-bead-generator bug shipped twice).
# It builds ONE generator, matches the repo's `random.seed(s); random.choice` recipe, and refuses a chain of one letter.
import random
def chain(seed, n):
    r = random.Random(seed)
    s = ''.join(r.choice('HP') for _ in range(n))
    random.seed(seed)
    assert s == ''.join(random.choice('HP') for _ in range(n)), "does not match the repo's recipe"
    assert 0 < s.count('H') < n, "a one-letter chain: the generator was rebuilt per bead"
    return s
if __name__ == "__main__":
    s = chain(1201, 300); print(s[:20], s.count('H'))
