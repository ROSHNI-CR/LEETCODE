class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows
        curr_row = 0
        step = -1  # Will flip to +1 on the first character at row 0

        for ch in s:
            rows[curr_row] += ch
            if curr_row == 0 or curr_row == numRows - 1:
                step = -step
            curr_row += step

        return "".join(rows)