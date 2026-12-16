class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {} 

        for n in nums: 
            if n in hashMap: 
                hashMap[n] += 1
            else: 
                hashMap[n] = 1
        
        hashMap = dict(sorted(hashMap.items(), key=lambda x: x[1], reverse=True))
        return list(hashMap.keys())[:k]            

            