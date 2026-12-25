class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = ""
        best = 0 

        for ch in s: 
            if ch in window: 
                window = window[window.index(ch) + 1: ]
            window += ch 
            best = max(best, len(window))

        return best 