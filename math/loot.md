# Loot

## Weighted selection

For eligible entries with positive weight `w_i`:

```text
P(item_i per roll) = w_i / Σ w
ExpectedQuantity_i = rolls × P(item_i) × E[quantity_i]
```

Without-replacement rolls require conditional probabilities; do not multiply the single-roll chance blindly.

## Time to acquire

For independent attempts with drop probability `p`:

```text
P(at least one by n attempts) = 1 - (1 - p)^n
ExpectedAttempts = 1 / p
```

Pity, guaranteed drops, lockouts, eligibility, party allocation, and duplicate protection change the distribution and should be simulated explicitly.

## Audit

- Separate item creation rate from player receipt rate.
- Report median and p90 acquisition attempts, not only expectation.
- Include run duration and lockout to estimate acquisition time.
- Check whether valuable byproducts or resale dominate the intended reward.
- Treat rarity labels as presentation; balance against actual probability and utility.
