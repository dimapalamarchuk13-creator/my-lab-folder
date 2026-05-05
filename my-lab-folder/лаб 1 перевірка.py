import unittest

def sorted_squares(nums):
    n = len(nums)
    result = [0] * n
    left, right = 0, n - 1
    pos = n - 1

    while left <= right:
        if abs(nums[left]) > abs(nums[right]):
            result[pos] = nums[left] ** 2
            left += 1
        else:
            result[pos] = nums[right] ** 2
            right -= 1
        pos -= 1

    return result


class TestSortedSquares(unittest.TestCase):

    def test_example_1(self):
        self.assertEqual(
            sorted_squares([-4, -2, 0, 1, 3]),
            [0, 1, 4, 9, 16]
        )

    def test_example_2(self):
        self.assertEqual(
            sorted_squares([1, 2, 3, 4, 5]),
            [1, 4, 9, 16, 25]
        )


if __name__ == "__main__":
    unittest.main()
    