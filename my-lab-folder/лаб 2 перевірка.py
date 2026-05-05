import unittest

def longest_sequence(cards):
    if not cards:
        return 0

    zeros = cards.count(0)
    nums = sorted(set(x for x in cards if x != 0))

    n = len(nums)
    left = 0
    max_len = 0

    for right in range(n):
        while left <= right:
            needed = nums[right] - nums[left] - (right - left)
            if needed <= zeros:
                break
            left += 1

        current_len = right - left + 1 + zeros
        max_len = max(max_len, current_len)

    return max_len


class TestLongestSequence(unittest.TestCase):

    def test_example1(self):
        cards = [0, 10, 15, 50, 0, 14, 9, 12, 40]
        self.assertEqual(longest_sequence(cards), 7)

    def test_example2(self):
        cards = [1, 1, 1, 2, 1, 1, 3]
        self.assertEqual(longest_sequence(cards), 3)

    def test_example3(self):
        cards = [5, 6, 5, 6, 5, 6, 5, 6, 5, 6, 5, 0, 0]
        self.assertEqual(longest_sequence(cards), 4)


if __name__ == "__main__":
    unittest.main()