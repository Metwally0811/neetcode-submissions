class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count=1
        longest=0
        uni=set(nums)
        
        # length=len(uni)
        # if length==0:
        #     return 0
        for num in uni:
            count=1
            if num-1 in uni:
                continue
            x=num
            while((x+1) in uni):
                count=count+1
                x=x+1
            longest=max(longest,count)

        return longest