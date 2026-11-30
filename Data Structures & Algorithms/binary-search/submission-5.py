class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1

        if target not in nums:
            return -1

        while l<r:
            mid = (l +r)//2
            print(l,r,mid,nums[mid])
            if nums[mid]>= target:
                r = mid
            else:
                l = mid +1 

        print("loop break", l,r)
        return l
            
