class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # return the gas index where you can travel around the circuit once clockwise, else -1

        # reduce redudant calls

        # brute force: for each iteration, we check if there is a cycle. 
        # the coding would be weird, since you'd have to go back to 0 and continue the enumeration
        
        # if total ever becomes negative, we become greedy and move to the next. 
        # set the starting position to the next position

        # verify the route exist through checking the total gas coverage is bigger or equal to the cost. 
        if sum(cost) > sum(gas):
            return -1
        
        total = 0
        start = 0

        for i in range(len(gas)):
            total += gas[i] - cost[i]
            if total < 0:
                total = 0
                start = i + 1

        return start

        # Space O(1)
        # Time O(n)
         
        