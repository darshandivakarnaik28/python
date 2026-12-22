class Solution:
    def redOrGreen(self, s: str) -> int:
        r=0
        g=0
        for colour in s:
            if colour=="R":
                r+=1
            elif colour=="G":
                g+=1
        if g>r:
            return r
        else:
            return g
                