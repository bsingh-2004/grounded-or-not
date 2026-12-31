"""Compare short English answers with a policy using simple word rules."""

import re


def trim_decimal(match):
    # Remove only trailing decimal zeros. For example, 10.00 becomes 10.
    return match.group().rstrip("0").rstrip(".")


def normalize(text):
    text = text.lower().strip().rstrip(".!").replace("’", "'")
    text = text.replace("can't", "can not").replace("cannot", "can not")
    text = text.replace("won't", "will not").replace("n't", " not")
    text = re.sub(r"\d+\.\d+", trim_decimal, text)
    return " ".join(text.split())


def split_claims(text):
    # A decimal point in 3.5 has no space after it, so it stays intact.
    sentences = re.split(r"(?<=[.!?])\s+|\n", text)
    claims = []
    verbs = {"is", "are", "can", "will", "do", "does", "costs", "takes", "take", "includes"}

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        # Avoid turning a condition into a statement of fact.
        words = normalize(sentence).split()

        if sentence.endswith("?") or {"if", "unless", "when"}.intersection(words):
            claims.append(sentence)
            continue

        parts = re.split(r",?\s+(?:and|but)\s+", sentence, flags=re.I)

        # Keep lists like "Books and pens are free" together.
        can_split = True

        for part in parts:
            if not verbs.intersection(normalize(part).split()):
                can_split = False
                break

        if can_split:
            claims.extend(parts)
        else:
            claims.append(sentence)

    return claims


def find_evidence(claim, statements):
    """Use Jaccard similarity to find evidence, then check the actual wording."""

    target = normalize(claim)

    if not target or claim.endswith("?"):
        return None, 0.0

    words = set(target.split())
    best_match = None
    best_score = 0.0

    for statement in statements:

        if statement.endswith("?"):
            continue

        text = normalize(statement)

        if text == target:
            return statement, 1.0

        other = set(text.split())
        shared = words.intersection(other)
        total = words.union(other)

        score = len(shared) / len(total)

        if score > best_score:
            best_match = statement
            best_score = score

    return best_match, best_score


def remove_negation(text):
    """Handle simple negatives such as 'is not free' and 'does not work'."""

    if " not only " in text or text.count(" not ") != 1:
        return text

    if " does not " in text:
        subject, action = text.split(" does not ", 1)
        words = action.split()

        words[0] += "s"  # Regular verbs only, for example work -> works.

        return subject + " " + " ".join(words)

    if " do not " in text:
        return text.replace(" do not ", " ")

    for verb in ["is", "are", "can", "will"]:
        if " " + verb + " not " in text:
            return text.replace(" not ", " ")

    return text


def different_amount(answer, policy):
    """Compare one exact price or quantity with otherwise identical wording."""

    if not {"costs", "fee", "price", "exactly"}.intersection(policy.split()):
        return False

    for limit in ["within", "up to", "at least", "at most", "about",
                  "from", "more than", "less than"]:

        if limit in policy:
            return False

    # Mask the number so we can compare the rest,
    # including the currency or unit.
    number = r"\d+(?:\.\d+)?"

    if len(re.findall(number, policy)) != 1 or len(re.findall(number, answer)) != 1:
        return False

    return answer != policy and re.sub(number, "#", answer) == re.sub(number, "#", policy)


def classify(claim, evidence):

    if not evidence:
        return "Unsupported", "No matching statement found."

    answer = normalize(claim)
    policy = normalize(evidence)

    if answer == policy:
        return "Supported", "The policy states this directly."

    if remove_negation(answer) == policy or remove_negation(policy) == answer:
        return "Contradicted", "One statement directly negates the other."

    if different_amount(answer, policy):
        return "Contradicted", "The stated amount differs from the policy."

    return "Unsupported", "The wording differs. The rule cannot verify this claim."


def check_answer(reference, answer):

    statements = split_claims(reference)
    results = []

    for claim in split_claims(answer):

        evidence, score = find_evidence(claim, statements)
        verdict, reason = classify(claim, evidence)

        results.append({
            "claim": claim,
            "verdict": verdict,
            "reason": reason,
            "evidence": evidence,
            "similarity_score": round(score, 2),
        })

    return results


if __name__ == "__main__":

    reference = input("Enter the policy: ")
    answer = input("Enter the AI answer: ")

    for result in check_answer(reference, answer):

        print(result["claim"], "-", result["verdict"])
        print(result["reason"])

        if result["evidence"]:
            print("Closest policy statement:", result["evidence"])
