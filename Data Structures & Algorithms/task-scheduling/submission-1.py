from collections import deque, Counter
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cooldown = deque()
        cnt = Counter(tasks)
        # use -ve of tasks remaining to make a max heap
        ready = [(-remaining, task) for task, remaining in cnt.items()]
        heapq.heapify(ready)
        t = 0
        while ready or cooldown:
            # take next available task if there are any ready
            if ready:
                task = heapq.heappop(ready)
                task = (task[0] + 1, task[1])
                # if this type still has remaining runs, add it to the cooldown queue where it waits n cycles
                if task[0] < 0:
                    cooldown.append((task, t + n))

            # move tasks whose cooldown is over back into the ready heap
            if cooldown and cooldown[0][1] <= t:
                heapq.heappush(ready, cooldown.popleft()[0])

            # increment time passed
            t += 1

        return t