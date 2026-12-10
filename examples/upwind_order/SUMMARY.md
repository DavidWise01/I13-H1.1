# The swirl's floor: what the upwind fix cost, and what a limiter won back

*One page. Each number cites its bound row in `machina/BOUND_t_upwind_order.md`, written as (UOn).*

**The problem.** The swirl solver's quantity G (s·u_φ) must never go below zero. With the central stencil, it did. At the step where the leak was born, 7 nodes went negative (UO30), 11 after one full step (UO43), and by step 20 of the stored run, 53 (UO65). The leak was deepest at step 5, at −0.00248 (UO66).

**The first fix and its price.** One-sided (upwind) advection removed the negatives. In 1-D it is first order: its error ratio per halving of the grid is 1.98 (UO2), against central's 3.98 (UO1). In a full time-stepped run at 32 cells, its error was 7.48× central's (UO6).

**The limiter.** A minmod-limited stencil is second order where the field is smooth and falls back to one-sided only at peaks.
- **Its order in 1-D:** 1.22 at the worst cell (UO15) and 1.57 on average (UO16).
- **The same scheme with the limiter off (Fromm):** it went to −0.0088 (UO19) where the limiter stayed at +7.9e-8 (UO18).

**In the real 2-D swirl:**
- **At the leak's birth stage:** the limiter gave 0 negatives (UO32), where Fromm gave 8 (UO35). Its safety margin was +0.0479 (UO34), matching the value derived before the run.
- **Over three full Heun steps:** all six stages stayed clean, and the margin widened to +0.0667 (UO58).
- **Energy toll:** −0.41% after one step (UO52) and −1.12% after three (UO59), easing step by step.

**Does it move the ring?** After three steps the limiter's ring sits 0.000316 from the central ring's (UO67), against 0.0631 of travel (UO69). That's a separation of 200× (UO70). The radii differ by 0.0025% (UO68).

**What this does not show.** Runs longer than three steps (about 60M machine steps for twenty), any other grid, or viscosity regimes other than NU = 0.01.
