# Grounded or Not

A simple rule-based Python application that checks whether an AI-generated answer is supported by a reference document.

The checker identifies individual claims, finds relevant evidence and classifies each claim based on the information available in the reference document.

## Features

- Claim extraction from AI-generated answers
- Text normalization
- Jaccard similarity for evidence retrieval
- Numerical comparison
- Simple negation detection
- Claim-level verdicts with explanations
- 17 automated unit tests

## Technologies Used

- Python 3
- re (Regular Expressions)
- unittest (Unit Testing)

No external dependencies, paid APIs or language models are required.

## Project Structure

- checker.py — Main implementation of the grounding checker.
- test_checker.py — Automated unit tests.
- README.md — Project documentation.
- .gitignore — Excludes unnecessary files from version control.

## How to Run

Clone the repository:

    git clone https://github.com/bsingh-2004/grounded-or-not.git

Navigate to the project directory:

    cd grounded-or-not

Run the application:

    python checker.py

Enter the reference document followed by the AI-generated answer.

## Example

### Reference Document

Returns are free. The delivery fee is ₹50. Refunds are available within 7 days.

### AI-Generated Answer

Returns are free. The delivery fee is ₹100. Customers receive free gifts. Refunds are available within 7 days.

### Expected Results

| Claim | Verdict | Reason |
|---|---|---|
| Returns are free. | Supported | Directly stated in the reference. |
| The delivery fee is ₹100. | Contradicted | The reference specifies ₹50. |
| Customers receive free gifts. | Unsupported | No information about free gifts is provided. |
| Refunds are available within 7 days. | Supported | Matches the reference document. |

## How It Works

### 1. Claim Extraction

The reference document and AI-generated answer are divided into sentences and simple independent clauses.

### 2. Text Normalization

Text is converted to lowercase. Common contractions, unnecessary whitespace and decimal formats are normalized.

### 3. Evidence Retrieval

Jaccard similarity is used to identify the most relevant reference statement for each claim.

    Jaccard Similarity = Common Words / Total Unique Words

Exact matches are given priority.

### 4. Claim Classification

Each claim is classified into one of three categories.

- **Supported** — The reference directly supports the claim.
- **Contradicted** — A direct negation or a clear numerical conflict is detected.
- **Unsupported** — The available evidence is insufficient to verify the claim.

Similarity alone does not determine whether a claim is supported. Additional comparison rules are applied to the selected evidence.

## Testing

Run the automated tests using:

    python -m unittest -v

The project includes 17 automated tests covering:

- Fully supported answers
- Unsupported answers
- Partially supported answers
- Compound sentences
- Numerical contradictions
- Decimal normalization
- Negation detection
- Conditional statements
- Evidence selection
- Empty inputs

All 17 included tests passed during development.

## Limitations

- The checker relies on word overlap and predefined rules.
- It may fail to identify semantically equivalent sentences with different wording.
- Complex grammatical structures and conditional statements may produce incorrect results.
- Numerical comparisons are limited to simple cases.
- A shared word can sometimes lead to irrelevant evidence being retrieved.

For example, the checker may classify "There is no charge for returns" as unsupported even when the reference states "Returns are free."

## Future Improvements

With more time, I would explore sentence embeddings to improve semantic matching and recognize paraphrased claims.

I would also evaluate Natural Language Inference (NLI) models to improve contradiction detection and test the checker against a larger, manually labelled dataset.