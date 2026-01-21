class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        def canCut(intervals):
            # Sort by start position
            intervals.sort()
            
            # Merge overlapping intervals and count gaps
            merged_end = intervals[0][1]
            gaps = 0
            
            for start, end in intervals[1:]:
                if start >= merged_end:
                    gaps += 1
                    if gaps >= 2:
                        return True
                merged_end = max(merged_end, end)
            
            return gaps >= 2
        
        # Extract horizontal intervals (y-coordinates)
        horizontal = [[r[1], r[3]] for r in rectangles]
        
        # Extract vertical intervals (x-coordinates)
        vertical = [[r[0], r[2]] for r in rectangles]
        
        return canCut(horizontal) or canCut(vertical)