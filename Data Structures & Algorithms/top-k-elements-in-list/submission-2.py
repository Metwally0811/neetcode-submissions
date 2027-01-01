class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        x=Counter(nums).most_common()
        freq=[]
        
        for i in range(k):
            freq.append(x[i][0])
        return freq