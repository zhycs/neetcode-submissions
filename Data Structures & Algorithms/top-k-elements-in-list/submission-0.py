class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = {}
        for n in nums:
            mp[n] = mp.get(n, 0) + 1
        
        mp_sorted = sorted(mp.items(), key=lambda x: x[1], reverse=True)

        results = []
        for i in range(k):
            results.append(mp_sorted[i][0])

        return results
