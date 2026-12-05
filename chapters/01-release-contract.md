# 1. Define what cannot regress

The candidate gets more workshop schedules right. It also tells a visitor to attend a workshop that was canceled. An average cannot tell you whether those two changes are interchangeable. That is a release policy decision, and it belongs in the protocol before anyone sees the candidate scores.

Our fictional assistant returns one schedule label for a named workshop. Expected labels come from a locked snapshot. Matching the label exactly passes the deterministic grader. That grader does not assess prose, accessibility, timestamps, or whether a reference schedule reflects reality. A family passes only if all its paraphrases pass. The mock release policy requires a higher family pass count and no newly wrong critical prompt. Even a passing report means “eligible for human review,” not “publish.” Missing and duplicate results are invalid evidence, not zeros or records to discard.

This lab addresses a system-version comparison. [Validating AI](https://github.com/nikbearbrown/validating-ai-one) already covers threshold tradeoffs, shifts and an introductory release decision. Here the work is constructing the software that can replay a claim about a specific version pair.

**Check:** If a cancellation response was wrong on both versions, would the no-new-error gate stop it? No; add a separate zero-current-critical-failures requirement if that is the real policy. Continue to [the locked cases](02-lock-cases.md).
