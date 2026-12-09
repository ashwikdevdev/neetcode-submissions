class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #time = (target - position)/speed
        # if car(time) > 
        if len(position) == 1:
            return 1

        cars = sorted(zip(position,speed), reverse=True)
        timemax = 0.0
        fleets = 0

        for pos, speed in cars:
            time = (target - pos)/speed

            if time > timemax:
                fleets +=1
                timemax = time
            
        return fleets
