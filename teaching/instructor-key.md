# Instructor key

One point per task for a checkable result.

1. Require gains at the family level and no newly wrong critical prompt. Human release permission is separate. A no-regression gate alone does not catch persistent errors.
2. The run reports file hashes for registry, two response files and grader. Unit tests show missing, extra and duplicated replies are rejected; a reused family ID across splits also fails. Renamed duplicates require a provenance audit.
3. Baseline 5/12, candidate 9/12, paired discordance 5 versus 1, exact illustration 0.21875. Prompt-level counts do not overcome dependence within families. Doubling the critical family yields 6/13 versus 9/13.
4. The canceled label became wrong in all ten variants; fixing those replies changes HOLD to ELIGIBLE FOR REVIEW, not deployed. Aggregate gain alone cannot do so.
5. Hold the candidate and give the release owner a stop/rollback trigger for a confirmed live cancellation conflict. Preserve the old lock and collect fresh source families for independent evidence; never promote this synthetic trial to actual user results.
