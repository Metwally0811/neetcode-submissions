class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uni = set(nums)
        longest = 0
        for num in uni:
            if num - 1 not in uni:
                count = 1
                while num + 1 in uni:
                    count += 1
                    num += 1
                longest = max(longest,count)

        return longest