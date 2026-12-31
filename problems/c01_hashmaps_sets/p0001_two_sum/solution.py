class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}

        for i, num in enumerate(nums):
            if target - num in seen:
                return [i, seen[target - num]]

            seen[num] = i

        return []
