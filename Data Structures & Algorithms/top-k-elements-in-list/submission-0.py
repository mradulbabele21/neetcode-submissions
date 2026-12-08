class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        li = [0]*2001
        for i in nums:
            li[i+1000] += 1
        ans = []
        while k != 0:
            mx = -1
            id = 0
            for i in range(2001):
                if li[i] > mx : 
                    id = i - 1000
                    mx = li[i]
            ans.append(id)
            li[id+1000] = 0
            k-=1
        
        return ans
