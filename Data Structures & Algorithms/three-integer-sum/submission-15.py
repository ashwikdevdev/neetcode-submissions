class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        diffdict = {}
        nums = sorted(nums)
        lsout = []
        print(nums)
        for i in range(len(nums)-2):
            print(nums[i])
            if nums[i] == nums[i-1] and i>0:
                continue
            l,r = i+1, len(nums)-1
            diff = 0 -nums[i]
            while l<r:
                sum = nums[l] + nums[r]
                # print(f'diff: {diff}, sum: {sum}')
                if sum == diff:
                    lsout.append([nums[i],nums[l],nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif sum > diff:
                    r-=1
                else:
                    l+=1
                
                    
        return lsout
                



        