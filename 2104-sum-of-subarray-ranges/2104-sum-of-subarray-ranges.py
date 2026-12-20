class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_contributions(is_max: bool) -> int:
            stack: list[int] = []
            total = 0

            for i in range(n + 1):
                cur = nums[i] if i < n else (float("inf") if is_max else float("-inf"))
                while stack and (
                    (nums[stack[-1]] <= cur) if is_max else (nums[stack[-1]] >= cur)
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    count = (mid - left) * (right - mid)
                    total += count * nums[mid]
                stack.append(i)

            return total

        return sum_contributions(True) - sum_contributions(False)
