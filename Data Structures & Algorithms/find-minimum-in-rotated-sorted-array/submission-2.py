class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        if nums[l]<nums[r]:
            return nums[l]
        while l<r:
            mid = (l+r)//2
            #nums=[4,5,0,1,2,3]
            if nums[mid]>nums[r]:
                l=mid+1
            else:
                r = mid
        
        return nums[r]



            