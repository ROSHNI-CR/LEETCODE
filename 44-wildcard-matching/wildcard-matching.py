class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        i = j = 0
        star_idx = -1
        match_idx = 0

        while i < len(s):
            if j < len(p) and (p[j] == '?' or p[j] == s[i]):
                i += 1
                j += 1
            elif j < len(p) and p[j] == '*':
                star_idx = j
                match_idx = i
                j += 1
            elif star_idx != -1:
                # Backtrack: have the last '*' consume one more character from s
                j = star_idx + 1
                match_idx += 1
                i = match_idx
            else:
                return False

        # Any remaining pattern characters must all be '*' to match empty suffix
        while j < len(p) and p[j] == '*':
            j += 1

        return j == len(p)