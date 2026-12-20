class Solution:
    def jump(self, nums: List[int]) -> int:
        # return the minimum # of jumps to the last position. 
        # brute force would be just iterating through every elements possible end point and finding the minumum
        # i think we can aim for O(n), where we have a count
        # this will check how far we can go and if its passed the length of the list

        # but how. 
        # having some max reach is valid, but how do we keep track of that

        # assumed that there is always a valid answer
        if len(nums) == 1:
            return 0

        count = 1
        max_reach = nums[0]
        current_end = nums[0]
        for i in range(len(nums)):
            reach = i + nums[i]
            max_reach = max(reach, max_reach)
            if i == len(nums) -1:
                return count
            if i == current_end:
                count += 1
                current_end = max_reach

        return count

        # O(n) Time
        # O(n) Space        