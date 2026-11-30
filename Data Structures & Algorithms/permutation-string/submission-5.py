class Solution:

    def make_fingerprint(self, string: str):
        arr = [0]*26
        for char in string:
            postn = ord(char.lower())-ord('a')
            arr[postn] += 1
        return arr

    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        arr_s1 = self.make_fingerprint(s1)
        
        left = 0
        right =len(s1)
        for char in s2:
            arr_s2 = self.make_fingerprint(s2[left:right])
            # print(s2[left:right],arr_s2)
            # print(arr_s1)

            if arr_s2 == arr_s1:
                return True

            right +=1 
            left +=1
        
        return False