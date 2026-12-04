class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        diffdict = {} 
        for i in range(len(numbers)):
            
            diff = target - numbers[i]
            if diff in diffdict:

                return [diffdict[diff]+1,i+1]
            diffdict[numbers[i]] = i

        return []
            
