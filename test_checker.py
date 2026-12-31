import unittest
from checker import check_answer


class CheckerTests(unittest.TestCase):

    # Helper function to compare actual and expected results
    def check_verdicts(self, policy, answer, expected):

        results = check_answer(policy, answer)

        actual = [result["verdict"] for result in results]

        self.assertEqual(actual, expected)

    # College attendance policy
    policy = (
        "Students must attend at least 75% of classes. "
        "Lab attendance is tracked separately."
    )

    # Test 1: Fully supported answer
    def test_supported(self):
        self.check_verdicts(
            self.policy,
            "Students must attend at least 75% of classes.",
            ["Supported"]
        )

    # Test 2: Unsupported answer
    def test_unsupported(self):
        self.check_verdicts(
            self.policy,
            "Medical leave counts toward attendance.",
            ["Unsupported"]
        )

    # Test 3: Partially supported answer
    def test_mixed(self):
        self.check_verdicts(
            self.policy,
            "Lab attendance is tracked separately. "
            "Students can make up missed labs on Saturdays.",
            ["Supported", "Unsupported"]
        )




    # Test 4: Multiple claims in a single sentence
    def test_compound_answer(self):
        self.check_verdicts(
            "Returns are free.",
            "Returns are free, and shipping is free.",
            ["Supported", "Unsupported"]
        )


    # Test 5: Multiple facts in a policy sentence
    def test_compound_policy(self):
        self.check_verdicts(
            "Returns are free, and shipping is free.",
            "Returns are free.",
            ["Supported"]
        )


    # Test 6: Avoid incorrectly splitting a list
    def test_list_stays_together(self):
        self.check_verdicts(
            "Books and pens are free.",
            "Books and pens are free.",
            ["Supported"]
        )


    # Test 7: Conditional statements
    def test_condition(self):
        self.check_verdicts(
            "Returns are free if the item is sealed and the receipt is attached.",
            "The receipt is attached.",
            ["Unsupported"]
        )


    # Test 8: Decimal normalization
    def test_same_amount(self):
        self.check_verdicts(
            "The fee is $3.50.",
            "The fee is $3.5.",
            ["Supported"]
        )


    # Test 9: Numerical contradiction
    def test_changed_fee(self):
        self.check_verdicts(
            "The fee is ₹50.",
            "The fee is ₹60.",
            ["Contradicted"]
        )


    # Test 10: Numerical limits
    def test_changed_limit(self):
        self.check_verdicts(
            "Refunds are processed within 7 days.",
            "Refunds are processed within 5 days.",
            ["Unsupported"]
        )


    # Test 11: Negation detection
    def test_negation(self):
        self.check_verdicts(
            "Shipping is free.",
            "Shipping is not free.",
            ["Contradicted"]
        )


    # Test 12: Negative reference statement
    def test_negative_policy(self):
        self.check_verdicts(
            "Returns are not accepted.",
            "Returns are accepted.",
            ["Contradicted"]
        )


    # Test 13: Negative contractions
    def test_contraction(self):
        self.check_verdicts(
            "It works.",
            "It doesn't work.",
            ["Contradicted"]
        )


    # Test 14: Same words with different meanings
    def test_exact_match_wins_tie(self):
        self.check_verdicts(
            "Customers pay sellers. Sellers pay customers.",
            "Sellers pay customers.",
            ["Supported"]
        )


    # Test 15: Questions cannot establish facts
    def test_question_is_not_evidence(self):
        self.check_verdicts(
            "Is shipping free?",
            "Shipping is free.",
            ["Unsupported"]
        )


    # Test 16: Empty reference document
    def test_empty_policy(self):
        self.check_verdicts(
            "",
            "Returns are free.",
            ["Unsupported"]
        )


    # Test 17: Empty AI answer
    def test_empty_answer(self):
        self.check_verdicts(
            "Returns are free.",
            "",
            []
        )


if __name__ == "__main__":
    unittest.main()