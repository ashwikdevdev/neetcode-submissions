class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0]*len(temperatures)
        arr =  []
        for i , temperature in enumerate(temperatures):
            while arr and temperatures[arr[-1]] < temperature:
                prev = arr.pop()
                answer[prev] = i - prev
            arr.append(i)
        return answer
