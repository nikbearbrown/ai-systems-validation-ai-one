# 2. Lock the paired cases

A new wording of an old schedule is not a new source. Split tuning and evaluation by source family, not by prompt. The fixture records IDs for three tuning families and twelve evaluation families. The ten prompts per evaluation family paraphrase the same schedule question. In real work derive and audit family IDs from provenance; a disjoint list does not detect the same source renamed.

The registry includes the prompts, reference labels, critical-family flags, version IDs and split membership. A separate SHA-256 digest catches edits against the reviewed registry bytes. It provides identity, not proof of independence or authorization. The replay also prints fingerprints for both response files and the grader. A production registry should record the model snapshot, instructions, retrieval snapshot, sampling options and evaluator version, and keep the final reference set outside the tuning workflow. Our lock and fixtures are deliberately visible for teaching; they are not a secret holdout.

Require both versions to answer the same prompt IDs once, against the same references. Reject an unpaired or duplicated result before looking at percentages. Freeze references first; if you discover a labeling error, document a new evaluation version and rerun both sides, rather than repairing just the result you dislike.

**Check:** Explain why changing only family names cannot manufacture an independent holdout. Then [count the paired units](03-count-families.md).
