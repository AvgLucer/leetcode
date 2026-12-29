class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        left = 0
        bad = 0
        ans = float('inf')

        for right in range(len(blocks)):
            if blocks[right] == "W":
                bad += 1

            if right - left + 1 == k:
                ans = min(ans , bad)
                if blocks[left] == "W":
                    bad -=1
                left += 1
        
        return ans


        