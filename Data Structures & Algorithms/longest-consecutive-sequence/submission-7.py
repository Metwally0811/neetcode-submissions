class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count=0
        max=0
        uni=set(nums)
        new=set()
        length=len(uni)
        if length==0:
            return 0
        for num in uni:
            count=0
            if num in new:
                continue
            x=num
            while(1):
                if (x-1) in uni:
                    new.add(x-1)
                    count=count+1
                    x=x-1
                else:
                    break
            x=num
            while(1):
                if (x+1) in uni:
                    new.add(x+1)
                    count=count+1
                    x=x+1
                else:
                    break
            if(count>max):
                max=count

        return max+1