from collections import deque, Counter
import heapq 
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cooldown = deque()
        cnt = Counter(tasks)
        # use -ve of tasks remaining to make a max heap
        waiting = [(-remaining, task) for task, remaining in cnt.items()]
        heapq.heapify(waiting)
        t = 0
        print(waiting)
        while waiting or cooldown:
            # take next available task if there are any waiting
            if waiting:
                ready = heapq.heappop(waiting)
                ready = (ready[0]+1, ready[1])
                # if this type still has remaining runs, add it to the cooldown queue where it waits n cycles
                if ready[0] < 0:
                    cooldown.append((ready, t + n))
            
            # add completed cooldown tasks to the waiting queue
            if cooldown and cooldown[0][1] <= t:
                heapq.heappush(waiting, cooldown.popleft()[0])

            # increment time passed
            t += 1

        return t
