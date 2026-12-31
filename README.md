# Grounded or Not

This Python checker compares an AI answer with a short policy. For each claim, it prints a verdict, a reason and the closest policy statement it found.

## Run the checker

Use Python 3. No extra packages or API keys are needed.

```bash
python checker.py
```# Grounded or Not

This Python checker compares an AI answer with a short policy. For each claim, it prints a verdict, a reason and the closest policy statement it found.

## Run the checker

Use Python 3. No extra packages or API keys are needed.

```bash
python checker.py
```

Enter the policy on one line and the AI answer on the next.

**Policy**

Returns are free. The delivery fee is ₹50. Refunds are available within 7 days.

**AI answer**

Returns are free. The delivery fee is ₹100. Customers receive free gifts. Refunds are available within 7 days.

| Claim | Verdict | Reason |
|---|---|---|
| Returns are free. | Supported | The policy says this directly. |
| The delivery fee is ₹100. | Contradicted | The policy specifies ₹50. |
| Customers receive free gifts. | Unsupported | The policy says nothing about gifts. |
| Refunds are available within 7 days. | Supported | The time limit matches. |

## How it works

1. Split the policy and answer into sentences and simple clauses.
2. Normalize capitalization, common contractions and decimals.
3. Prefer an exact match. Otherwise, rank policy statements by Jaccard similarity, the number of shared words divided by the number of distinct words across both statements.
4. Mark exact matches as supported and direct negations or clear changes to a fixed amount as contradicted. Mark uncertain claims as unsupported.

A high similarity score alone cannot prove a claim. For example, the two delivery fee statements share almost every word but give different amounts.

## Run the tests

```bash
python -m unittest -v
```

The tests cover supported, unsupported and mixed answers, changed fees, negation, compound sentences and empty inputs.

## Limitations and next step

The checker can miss paraphrases. It marks “There is no charge for returns” as unsupported even when the policy says “Returns are free.” It can also pick a weak match because of one shared word, such as “free” in the gift example.

With more time, I would test sentence embeddings on paraphrases and keep the checks for changed amounts and negation.

Enter the policy on one line and the AI answer on the next.

**Policy**

Returns are free. The delivery fee is ₹50. Refunds are available within 7 days.

**AI answer**

Returns are free. The delivery fee is ₹100. Customers receive free gifts. Refunds are available within 7 days.

| Claim | Verdict | Reason |
|---|---|---|
| Returns are free. | Supported | The policy says this directly. |
| The delivery fee is ₹100. | Contradicted | The policy specifies ₹50. |
| Customers receive free gifts. | Unsupported | The policy says nothing about gifts. |
| Refunds are available within 7 days. | Supported | The time limit matches. |

## How it works

1. Split the policy and answer into sentences and simple clauses.
2. Normalize capitalization, common contractions and decimals.
3. Prefer an exact match. Otherwise, rank policy statements by Jaccard similarity, the number of shared words divided by the number of distinct words across both statements.
4. Mark exact matches as supported and direct negations or clear changes to a fixed amount as contradicted. Mark uncertain claims as unsupported.

A high similarity score alone cannot prove a claim. For example, the two delivery fee statements share almost every word but give different amounts.

## Run the tests

```bash
python -m unittest -v
```

The tests cover supported, unsupported and mixed answers, changed fees, negation, compound sentences and empty inputs.

## Limitations and next step

The checker can miss paraphrases. It marks “There is no charge for returns” as unsupported even when the policy says “Returns are free.” It can also pick a weak match because of one shared word, such as “free” in the gift example.

With more time, I would test sentence embeddings on paraphrases and keep the checks for changed amounts and negation.