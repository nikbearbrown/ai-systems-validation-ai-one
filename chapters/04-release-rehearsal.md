# 4. Rehearse a hold

The release decision is **hold the candidate**: it introduces a critical cancellation regression. The test does not say the baseline is safe in general, and it does not predict whether the next candidate will fail on another cancellation. The report names the version pair, reference lock, grader and stopping case. Preserve these alongside the run output so someone else can verify the decision.

Rehearse the next step without editing locked references: localize the cancellation defect using tuning families and add new source families to a separately versioned evaluation before asking for a second release decision. Once a lock has influenced tuning, rerunning it can guard against known regressions, but cannot serve as independent evidence of generalization.

A proposed pilot should name who can stop it, what observation stops it, and which behavior returns when it is stopped. For this fictional service, track confirmed canceled events separately from unknown statuses, with source update time, candidate version, denominator and escalation owner. If a live answer conflicts with a confirmed cancellation, suppress the affected answer and route it to a human rather than silently substituting an unverified result. The lab does not implement deployment, observation or rollback.

Complete the [worksheet](../teaching/learner-worksheet.md) by handing a reviewer a pinned command, expected report and the consequence of a failing critical case.
