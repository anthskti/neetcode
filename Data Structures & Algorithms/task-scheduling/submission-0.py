class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # return the number of cycles a cpu can run
        # with the introduction of identical runs have to be n diff from them 

        # i think we hashmap it, counting what we have.
        # then we iterate through the hashmap, and discount

        # but what if the diff is like 1, and output ix x, x, y, b, z, x it'd be better to just do x, y, x, b, x, z. 
        # hmm
        
        # we can have two dictionaries, one tracking the count and the other counting the last occurance
        
        count = Counter(tasks)
        last = {} # last location

        maxHeap = []
        for cnt in count.values():
            maxHeap.append(-cnt)

        heapq.heapify(maxHeap)
        
        time = 0 
        q = deque() # [-cnt, idleTime]
        
        while maxHeap or q: 
            time += 1

            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap)
                if cnt:
                    q.append([cnt, time + n])
            
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        
        return time

        # O(n * m) Time, where n length of list, m is the diff
        # O(n) Space

