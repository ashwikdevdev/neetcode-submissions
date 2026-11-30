class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_table={}
        max_freq = 0
        left = 0
        maxlen = 0

        for right in range(len(s)):

            if s[right] not in freq_table:
                freq_table[s[right]] = 1
            else:
                freq_table[s[right]] += 1
            
            max_freq= max(freq_table.values())
            
            if right-left+1 - max_freq > k:
                freq_table[s[left]]-=1
                left += 1
            
            maxlen = max(maxlen,right-left+1)
            
        return maxlen
  