# 3. Count the independent unit

| Family outcome | Count |
| --- | --- |
| Wrong to correct | 5 |
| Correct to wrong | 1 |
| Correct to correct | 4 |
| Wrong to wrong | 2 |

With equal family weight, baseline passes 5/12 and candidate passes 9/12. The prompt totals, 50/120 and 90/120, happen to show the same proportions: each family has the same ten prompts and no mixed outcomes in this fixture. Neither claim says how often a future visitor will ask these questions.

Under an illustrative null of independent discordant families with equally likely directions, six discordant families give a two-sided exact value of $2(1+6)/64=0.21875$. Treating the 60 discordant prompts as independent would instead give about $1.62\times10^{-7}$. The latter calculation assumes independence we deliberately broke. Neither calculation supplies population inference for constructed data. See the [NIST paired binary test reference](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mcnemar.htm). If dependence crosses family boundaries, even the family-level model needs revision.

A shift scenario: weight the canceled family twice and all others once. Baseline changes to 6/13 and candidate to 9/13; the gain shrinks from 4/12 to 3/13. This is a sensitivity calculation, not an estimate of real traffic. The release stop remains unchanged. For real data, report coverage and clustering assumptions, predeclare any weights, and distinguish resampling stochastic replies within a family from obtaining new families.

**Check:** Explain why adding 90 identical variants to the canceled family can change the prompt average but does not create 90 independent sources. Then [rehearse the hold](04-release-rehearsal.md).
