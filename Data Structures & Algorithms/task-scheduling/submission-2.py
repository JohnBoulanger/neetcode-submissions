from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        taskCount = Counter(tasks)
        cooldown = deque()
        ready = []

        # order ready tasks by how many of them we need to run
        for task, count in taskCount.items():
            heapq.heappush(ready, (-count, task))

        t = 0

        while ready or cooldown:
            # take ready task off
            if ready:
                count, task = heapq.heappop(ready)
                # add task to cooldown queue if there are more remaining
                if count < -1:
                    count += 1
                    cooldown.append((count, task, t + n))

            # if any, remove ready task off cooldown queue and put it in ready
            if cooldown and cooldown[0][2] <= t:
                count, task, _ = cooldown.popleft()
                heapq.heappush(ready, (count, task))

            t += 1

        return t