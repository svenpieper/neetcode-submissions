class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        nums_map = {}

        for num in nums:
            
            nums_map[num] = nums_map.get(num, 0) + 10
        
        res = []

        for i in range(k):
            
            max_val = max(nums_map, key=nums_map.get)
            res.append(max_val)

            del nums_map[max_val]

        return res           

        