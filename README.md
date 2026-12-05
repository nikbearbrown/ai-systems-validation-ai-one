# AI Systems Validation (AI Plus One)

## About the book

A rough first manuscript for applied ML and software engineers who can write tests and interpret rates. You will lock a reference set, pair two system versions on the same prompts, detect source-family leakage, and stop a release that improves average accuracy while breaking a cancellation case. The lab uses Python 3.9+ with synthetic workshop schedules and mock replies. It does not call a model.

## Start reading

Start with [Define what cannot regress](chapters/01-release-contract.md) and follow the [complete chapter index](chapters/README.md). Run the offline kit using the [lab instructions](lab/README.md). A private review PDF is supplied separately; no live reading site was found.

## Chapter guide

| Part | Chapter | What you practice |
| --- | --- | --- |
| Design an evaluation | [1. Define what cannot regress](chapters/01-release-contract.md) | Distinguish an improvement metric from a hard stop. |
| Design an evaluation | [2. Lock the paired cases](chapters/02-lock-cases.md) | Version the input registry and refuse family overlap or missing cases. |
| Interpret and act | [3. Count the independent unit](chapters/03-count-families.md) | Separate duplicate paraphrases from independent evidence. |
| Interpret and act | [4. Rehearse a hold](chapters/04-release-rehearsal.md) | Produce a replayable release recommendation and a monitoring plan. |

## How to teach or study it

Proposed 90-minute lab: design the gate, verify the manifest, audit pairing and the unit of analysis, then hand off a release decision. Use the [learner worksheet](teaching/learner-worksheet.md) before the [key](teaching/instructor-key.md). The assessed work is the runnable, version-specific comparison, not simply grading one response. [The planning blueprint](https://github.com/nikbearbrown/ai-plus-one-paper/blob/f9f44a39bd8ee70d678664f4d2f7dbfda9231732/book-queue/editorial-blueprints/61-ai-systems-validation-ai-one.md) is not a tested syllabus.

## What's in this repo

| Resource | Link | Coverage | Status |
| --- | --- | --- | --- |
| Manuscript | [Chapters](chapters/README.md) | Four chapters | Rough draft |
| Exercises and assessment | [Worksheet](teaching/learner-worksheet.md) | Five tasks | Draft, not classroom-tested |
| Answer key | [Key](teaching/instructor-key.md) | Five tasks | Draft |
| Code and dataset | [Lab](lab/README.md) | 12 eval families, 120 prompt pairs, two mock versions | Locally checked |
| Figures | [Paired outcome table](chapters/03-count-families.md) | One table in the manuscript | Included |
| Slides, standalone quizzes, videos | Not found | None | Not found |
| Exports | Not included in this repository | Manuscript and worksheet | Not in the source archive |

## Credits, license, and corrections

The workshop examples are original and fictional. The [legacy book](https://github.com/nikbearbrown/validating-output-from-ai-systems) has its own license and credit; no legacy prose or examples were copied. No reuse license has been granted here. Send corrections to the person who supplied the draft, with the chapter, run digest and expected behavior if applicable.
