class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        # get time to arrive at target sorted by end position
        timeToDest = [(target - pos) / v for pos, v in sorted(zip(position, speed), key=lambda x: x[0])]
        
        # work through timeToDest backwards, any cars who arrive before head are part of fleet with head
        fleets = 0
        while timeToDest:
            head = timeToDest[-1]
            while timeToDest and timeToDest[-1] <= head:
                timeToDest.pop()

            fleets += 1

        return fleets