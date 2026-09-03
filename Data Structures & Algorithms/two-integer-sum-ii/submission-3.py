class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        indices={}
        
        for i, n in enumerate(numbers, start=1):
            indices[n]=i
        
            
        
        for i in range(0, len(numbers), 1):
            diff=target - numbers[i]
            if diff in indices and (indices[diff] != i+1):
                return [i+1, indices[diff]]
        
        return []
