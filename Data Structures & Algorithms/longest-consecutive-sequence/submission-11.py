class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uni = set(nums)
        longest = 0
        for num in uni:
            count = 1
            if num - 1 in uni:
                continue
            x = num
            while x + 1 in uni:
                count += 1
                x += 1
            longest = max(longest,count)

        return longest