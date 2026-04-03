class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frq = {}
        for i in nums:
            if i not in frq:
                frq[i] = 1
            else:
                frq[i] += 1
        frq_l = list(frq.items())
        frq_l.sort(key=lambda x: x[1], reverse=True)
        res = [item[0] for item in frq_l[:k]]
        return res

nums = [1,2,2,3,3,3]
k = 2
a = Solution()
a.topKFrequent(nums,k)
        