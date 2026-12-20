from collections import deque, defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        inDegree = [0] * numCourses
        neighbors = defaultdict(list)
        topoOrder = []

        for node, prereq in prerequisites:
            inDegree[node] += 1
            # prereq for node
            neighbors[prereq].append(node)

        # add only courses with no prerequisites
        q = deque([i for i in range(numCourses) if inDegree[i] == 0])
        while q:
            node = q.popleft()
            # tell all of the nodes neighbors that this course is now done
            for n in neighbors[node]:
                inDegree[n] -= 1
                # n no longer has any prerequisites its waiting on, ready to run
                if inDegree[n] == 0:
                    q.append(n)

            # add node to order once done
            topoOrder.append(node)

        # a cycle means some courses never reach in-degree 0
        return topoOrder if len(topoOrder) == numCourses else []