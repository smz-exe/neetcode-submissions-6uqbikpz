from collections import defaultdict

class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        people = set()
        trusted_by = defaultdict(set)

        for a, b in trust:
            people.add(a)
            trusted_by[b].add(a)
            

        if len(people) == n:
            return -1
        
        for i in range(1, n + 1):
            if i not in people and len(trusted_by[i]) == n - 1:
                return i

        return -1
                

                
