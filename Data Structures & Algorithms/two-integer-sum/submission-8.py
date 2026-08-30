class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        
        indices={}
        for i, n in enumerate(nums):
            indices[n]=i


        for i in range(0,len(nums),1):
            diff=target-nums[i]
            if diff in indices and indices[diff] != i:
                return [i,indices[diff]]
        return []
            
            

#copied the solution but after fully grasping it, two pass hash maps.