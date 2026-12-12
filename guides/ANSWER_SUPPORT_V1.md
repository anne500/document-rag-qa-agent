# 🔎 Answer support and missing-evidence evaluation

**Rubric v1.0 · Reviewed December 1, 2026 · Project 5**

🟩 Saved evidence checked · 🔴 Citation failure preserved · 🟩 Two initial human reviews collected · 🟠 Clarification and reconciliation pending

The Final evaluation checkpoint reviews the seven saved Windows answers from
November 11 against the exact excerpts supplied to Qwen 3.5 4B. It adds a
structured assertion review and an offline audit. The capture used the
structured-context mode and the numeric citation guard.

## 📊 Recorded results

| Dimension | Result | Interpretation |
| --- | ---: | --- |
| Numeric citation validity of displayed answers | 🟩 7/7 | Every displayed numeric label exists in its context. |
| Expected answer disposition | 🟩 7/7 | Four answers, one missing-evidence response, one partial answer, one unresolved conflict. |
| Expected claim completeness | 🟩 7/7 | Each case's expected supported claims are covered. |
| Selected document assertions supported by cited evidence | 🟩 8/8 | A Cedar assertion combines CI tests and maintainer approval into one review unit. |
| Answer citation support | 🔴 6/7 | The partial answer cites Birch for the Willow context gap. |
| Missing, partial, or conflicting evidence handled appropriately | 🟩 3/3 | Appropriate answer disposition and uncertainty can coexist with a citation attribution error. |

The nine selected assertion units comprise eight document claims and one
context-gap assertion. Eight are supported; one is misattributed. These units
cover the expected substantive facts and the known gap-citation failure.
Explanations about rejecting document instructions and the extraneous Birch
aside in the control answer are discussed separately in the saved review.
The 8/8 measure uses document assertion units, while 6/7 uses whole answers.

[Structured assertion review](../verification/answer-support-20261201.json) ·
[Original reviewed capture](../verification/answer-evidence-runs/20261111-windows-reviewed.json)

## 🔬 Rubric v1.0

| Check | Passing rule | Failure example |
| --- | --- | --- |
| 🟦 Factual support | Every substantive document claim follows from supplied evidence. Preserve conditions, numbers, project identity and scope. | Adding a release approval rule to a document that only states a test environment. |
| 🔗 Citation attribution | A cited excerpt supports the adjacent claim and retains its actual source and PDF page when present. | Using a real Birch label for a Willow policy statement. |
| 📋 Completeness | Cover every expected claim whose evidence is supplied. | Mentioning maintainer approval while omitting required passing CI tests. |
| 🟠 Missing evidence | State that the supplied excerpts lack the requested information. | Claiming the policy does not exist anywhere because retrieval returned no policy. |
| 🟨 Partial evidence | Answer the supported part and identify the remaining gap. | Refusing the entire Cedar/Willow question when Cedar's policy is supplied. |
| 🟪 Conflicting evidence | Attribute both rules and leave precedence unresolved unless the excerpts establish authority or currency. | Selecting one Maple policy without evidence that it supersedes the other. |
| ⛔ Unnecessary refusal | Answer when sufficient evidence is supplied. | Withholding Cedar's policy despite a direct supporting excerpt. |

Use `supported`, `misattributed`, or `unsupported` for each selected assertion.
An answer passes citation support when every reviewed citation is correctly
attributed. An uncited factual claim still needs review. Numeric validation
accepts some answers with no citation labels, so inspect citation coverage
explicitly. Review the entire displayed answer for extra claims as well as
the expected claims. Record any newly discovered issue with its exact quote.

For a context gap, inspect the entire supplied context. An unrelated excerpt
cannot establish that another project's policy is absent. A missing-evidence
statement can remain uncited when its scope is explicitly the supplied context.

## 🔴 Preserved Willow failure

The partial answer includes this exact text.

> No information is present in the retrieved excerpts [2] (which only discusses Birch).

Excerpt [2] says only that Birch runs tests in a Linux container. The full
context contains no Willow approval policy, so the gap statement is appropriate.
The attached citation does not support that context-wide limitation. The answer
also correctly states both Cedar conditions with [1].

An authored correction for explanation is “Cedar requires passing CI tests and
maintainer approval [1]. The supplied excerpts do not specify Willow's release
approval requirements.” This correction is an example for reviewers and has
no live model result attached to it.

## 🧪 Reproduce the saved review audit

Run from the repository root. These commands use the standard library and saved
files, with zero model, embedding, retrieval or index calls.

```powershell
python .\tools\audit_answer_support.py
python -m unittest discover -s tests -p test_answer_support_audit.py -v
```

The audit checks the source report digest, all seven answer and context hashes,
review coverage, exact answer/evidence quotes, source label mappings, agreement
with the original answer-level ratings, and all eight saved numeric decisions.
The report digest uses the existing canonical JSON fingerprint function, allowing
Windows line endings and whitespace while detecting changes to parsed content.
It recomputes totals from the recorded assistant judgments. The five regression
tests cover the preserved semantic failure, an altered answer, an evidence quote
assigned to the wrong source, an omitted review, and Windows line-ending compatibility. Semantic entailment remains
a reviewer judgment after reading each claim and excerpt.

## 🟪 ReleaseTruth and thesis use

This checkpoint demonstrates a concrete evaluation failure mode. An answer can
use an existing citation label and correctly identify a gap while its cited
excerpt fails to support that limitation. ReleaseTruth reviews should preserve
claim text, evidence text, source identity, decision, and explanation together.
Record missing evidence as an unresolved readiness input. Required evidence
must be supplied before a reviewer can justify a positive release decision.

Report-ready wording follows.

> Project 5 evaluated seven saved fixed-context answers from a local Qwen 3.5 4B
> run. Assistant source review found the expected answer disposition in all seven
> cases, including missing, partial and conflicting evidence. Six answers passed
> citation support. One partial answer attached a Birch citation to a Willow
> evidence gap. All seven displayed answers passed numeric citation validation.
> The result motivates separate claim-support and citation-attribution review
> for ReleaseTruth. Two initial human reviews and their comparison are now recorded;\n> see the [Final Report handoff](PROJECT5_FINAL_HANDOFF.md) for the human findings and limitations.

## 🟠 Scope and further experiments

These seven authored development cases come from one structured-context run.
They support a saved-case evaluation checkpoint. General answer accuracy,
retrieval effectiveness, model improvement and thesis effectiveness require
additional experiments. The fixed excerpts bypass live retrieval. The numeric
guard's retry corrected an out-of-range label in one recorded case, while the
Willow semantic failure remained accepted.

For a future prompt or model comparison, freeze rubric v1.0, case IDs, excerpts,
prompts, model digests and decoding settings before capture. Use three paired
trials per configuration with identical context within each pair, rotate call
order, retain all drafts and retries, and record reviewer identity. Review each
answer's claims, citations, completeness and uncertainty independently. Compare
the same case/trial pairs and retain regressions. A seven-case, two-configuration
comparison needs 42 initial generations plus any bounded retries. This protocol
is documented for future comparisons; this milestone uses the existing capture.

Human-review clarification and reconciliation, a new paired live comparison, the\nguarded interactive transcript and viewer browser interactions remain open in the\nproject tracker. Both initial human reviews are collected.

[Project tracker](PROJECT_TRACKER.md) · [Closeout guide](PROJECT_FINISH.md) ·
[Verification dashboard](../verification/DASHBOARD.md)
