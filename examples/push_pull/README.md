# push_pull: gravity /\ void on the three bodies (I-13)
- Pull: gravity of everything in the galaxy. That is Sgr A*, the disk and bulge, and the halo that holds 230 km/s, with enclosed mass treated as spherical.
- Push: the void, a uniform energy of empty space whose outward push grows with distance, a = +Λc²r/3. Λ = 1.1×10⁻⁵² m⁻² is an input.

## Where the push wins
| | value | stamp |
|---|---|---|
| push / pull at the Sun's orbit (8.2 kpc) | 4.0e-6 | LIT |
| push / pull at Earth's orbit (1 AU) | 8.3e-23 | LIT |
| galaxy's tide across 1 AU / Sun's pull on Earth | 2.1e-17 | LIT |
| push = pull, galaxy with a 10¹² M☉ halo cut-off | 1.11 Mpc | LIT |
| push = pull, flat halo never cut off | 4.11 Mpc | LIT |

Pull rules everything from Earth out to about 1 Mpc. Past that, the void pushes harder.

## The Sun around Sgr A*, two galactic years
The Sun starts at 8.2 kpc with today's velocity: 242 km/s along its orbit, 11 km/s outward. It is integrated for 876 steps of 0.5 Myr each. Leapfrog (kick-drift-kick) uses the pull and the push together.

| run | energy drift | orbit | stamp |
|---|---|---|---|
| leapfrog, with halo | 6.7e-7 | stays between 8.12 and 9.19 kpc (a rosette) | LIT |
| known-bad: forward Euler, with halo | 2.2% | spirals out to 10.5 kpc | LIT (noise) |
| leapfrog, halo removed | 7.4e-4 relative (of a near-zero energy) | barely bound (E ≈ −0.0007), flung out to 53 kpc and still climbing | LIT |

- At today's speed the Sun stays home only because of the halo. Without it, the Sun is all but loose from the galaxy.

## Earth around the Sun, 100 years
Integrated in the Sun's frame: 200 steps per year, in 10 programs of 10 years each, with the galaxy's tide and the void's push included.
- Energy drift: 1.6e-10.
- With and without the tide and push, the final positions agree to every printed digit. At this resolution Earth's year cannot feel the galaxy or the void at all (LIT).
- Earth's loop rides on the Sun's galactic orbit unchanged. The three scales separate cleanly.

Cost: about 41M VM steps (including the saved orbit paths), plus one run that hit the step ceiling (square root at 50 iterations) and one with an exponent literal.
