class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # return the interval list with the appended interval + non overlaping logic

        # insert the interval where the intervals[i][0] <= newInterval[0] and intervals[i+1][0]
        # then run the overlapping function ontop
        if not intervals:
            return [newInterval]

        inserted = False 
        inserted_intervals = []
        for i in range(len(intervals)):
            if not inserted and intervals[i][0] > newInterval[0]:
                inserted_intervals.append(newInterval)
                inserted = True
            inserted_intervals.append(intervals[i])

        if not inserted:
            inserted_intervals.append(newInterval)
            inserted = True

        # now we just check the overlap
        res = []
        res.append(inserted_intervals[0])
        
        for i in range(1, len(inserted_intervals)):
            if res[-1][1] >= inserted_intervals[i][0]:
                res[-1][1] = max(res[-1][1], inserted_intervals[i][1])
            else:
                res.append(inserted_intervals[i])

        return res
        
        # Time O(n)
        # Space O(n) 