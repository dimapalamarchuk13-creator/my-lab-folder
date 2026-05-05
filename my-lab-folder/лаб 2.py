def longest_sequence(cards):
    if not cards:
        return 0

    # Кількість джокерів
    zeros = cards.count(0)

    # Видаляємо 0 і дублікати
    nums = sorted(set(x for x in cards if x != 0))

    n = len(nums)
    left = 0
    max_len = 0

    for right in range(n):
        # скільки чисел потрібно, щоб зробити послідовність
        while left <= right:
            needed = nums[right] - nums[left] - (right - left)
            if needed <= zeros:
                break
            left += 1

        max_len = max(max_len, right - left + 1)

    # додаємо джокери
    return max_len + zeros