from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if s == t:
            return s
 
        have = 0
        res_len = float("inf")
        t_freq_map = defaultdict(int)
        window_freq_map = defaultdict(int)
        for ch in t:
            t_freq_map[ch] += 1
        need = len(t_freq_map)

        left_index = 0

        for right_index in range(0, len(s)):
            window_freq_map[s[right_index]] += 1
            
            if s[right_index] in t and window_freq_map[s[right_index]] == t_freq_map[s[right_index]]:
                have += 1


            while have == need:
                if (right_index - left_index + 1) < res_len:
                    res_len = right_index - left_index + 1
                    res = [left_index, right_index]

                window_freq_map[s[left_index]] -= 1


                if s[left_index] in t and window_freq_map[s[left_index]] < t_freq_map[s[left_index]]:
                    have -= 1

                left_index += 1


        if res_len == float("inf"):
            return ""
        else:
            left, right = res
            return(s[left:right+1])

