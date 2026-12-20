class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        singles = []

        for idx, val in enumerate(nums):
            if val not in singles:
                singles.append(val)
        
        return (len(singles) != len(nums))


