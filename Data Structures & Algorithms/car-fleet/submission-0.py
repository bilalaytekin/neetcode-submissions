class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        lineup = sorted([(position[i], speed[i]) for i in range(n)])
        times = [0]*n
        times[n-1] = (target-lineup[-1][0])/lineup[-1][1]
        for i in range(n-2, -1, -1):
            times[i] = max(
                times[i+1],
                (target-lineup[i][0])/lineup[i][1]
                )
        return len(set(times))