class Solution:
    def timeneededcalc(self, k: int, piles:list[int]):
        timeneeded = 0
        for pile in piles:
            timeneeded+= (pile+k-1)//k #ceiling division fuctn in python
        return timeneeded
            


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # min_k = 1
        # max_k = max(piles)


        # Check for mininmum time needed > h and exit early(notimplemented):
        # if self.timeneededcalc(min_k,piles) > h:
        #     return None
        
        # arr_k = list(range(1, max_k+1))

        left = 1
        right=max(piles)
        #arr_k = [1,2,3,4]
        #timeneeded would be = [10,6,5,4]
        while left < right:
            mid = (left+right)//2
            #If time needed is more then h,
            #left = mid, at a higher k value, time would be viable
            if self.timeneededcalc(mid,piles) > h:
                left = mid + 1
            
            else:
                right = mid 
        return left



