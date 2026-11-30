class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums:
            return -1
        l=0
        r = len(nums)-1
        while l<r:
            
            mid = (l+r)//2
            print('left: ',l,'right: ',r,'mid: ',mid)
            if nums[mid]<nums[r]:
                r = mid
            else:
                l = mid+1
        cut = r

        # 2. Set search bounds on the correct sorted half without slicing
        if cut == 0:
            l, r = 0, len(nums) - 1
        elif target >= nums[0]:
            l, r = 0, cut - 1
        else:
            l, r = cut, len(nums) - 1


        while l<r:
            mid = (l+r)//2
            if target>nums[mid]:
                l = mid+1
            else:
                r = mid
        return r

        # print(cut)
        # arr1 = nums[cut:]
        # arr2 = nums [0:cut]
        # print(arr1,arr2)

        # if target >= arr2[0]: #Bigger array, comes first no buffer shift
        #     arr = arr2
        #     print(arr2)
        #     buffer = 0
        # else: 
        #     arr = arr1
        #     print(arr1)
        #     buffer = len(arr2)

        # l=0
        # r=len(arr)-1
        # while l<r:
        #     mid = (l+r)//2
        #     print('left: ',l,'right: ',r,'mid: ',mid)
        #     if arr[mid]>target:
        #         l = mid+1
        #     else:
        #         r = mid
        # print(r,arr[r])
        # return r+buffer

        


