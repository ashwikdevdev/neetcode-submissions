class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ##
        #//  non_repeating_substring.py
        #//  
        #//
        #//  Created by Ashwik Raj on 28/11/26.
        #//

        # import sys

        # s = "".join(sys.argv[1:])

        # if not s:
        #     s = input("Enter the string:")
        # else:
        #     print(f"CLI input detected")
            
        # s = "".join(s.split())

        # print(f"Calculating non-repeating substring length for: {s} ")

        left = 0
        charset = set()
        maxlen= 0


        for right in range(len(s)):
            while s[right] in charset:
                charset.remove(s[left])
                left += 1
            charset.add(s[right])
            curr_len = right - left + 1
            
            if maxlen < curr_len:
                maxlen = curr_len
                
        return maxlen
            
    

    

