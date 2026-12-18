from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        need = collections.Counter(t)
        window = {}

        left = 0
        right = 0
        required = len(need)
        have = 0
        
        res = ""
        min_len = float("inf")

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char,0) + 1
        
            if char in need and window[char] == need[char]:
                have += 1
            
            while have == required:
                if right - left +1 < min_len:
                    min_len = right - left  + 1
                    res = s[left:right + 1]
                
                left_char = s[left]
                window[left_char] -=1

                if left_char in need and window[left_char] < need[left_char]:
                    have -=1
                
                left +=1

        return res



