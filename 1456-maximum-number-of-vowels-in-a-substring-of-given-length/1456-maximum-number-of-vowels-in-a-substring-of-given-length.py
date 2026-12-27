class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        window_vows = 0

        for i in range(k):
            if s[i] in "aeiou":
                window_vows +=1
        
        max_vows = window_vows
    
        for right in range(k,len(s)):
            if s[right -k] in "aeiou":
                window_vows -=1
            if s[right] in "aeiou":
                window_vows +=1
            max_vows = max(max_vows , window_vows)

        return max_vows