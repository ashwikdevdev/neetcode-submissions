class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_speed = 1
        max_speed = max(piles) #MaxSpeed is biggest pile, unoptimised
        ans =  min_speed 
        while min_speed<max_speed:
            mid = (min_speed+max_speed)//2
            total = 0

            for pile in piles:
                total += (pile+mid-1)//mid  

            if total<=h:
                max_speed = mid 
            else:
                min_speed = mid+1

        return min_speed