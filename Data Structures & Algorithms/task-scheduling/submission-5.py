class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = Counter(tasks)
        q = deque()
        maxHeap = [-cnt for cnt in counter.values()]
        heapq.heapify(maxHeap)

        time = 0
        while maxHeap or q:
            time+=1
            if maxHeap:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    q.append([count, time + n])

            if q and q[0][1] == time:
                frq = q.popleft()[0]
                heapq.heappush(maxHeap,frq)
        return time