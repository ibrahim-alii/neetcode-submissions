class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # car overtaking drives at speed of car it was overtaking
        # add speed to position to find position every hour
        # speed + position every hour
        # keeps pair of fleets (pops if reach)
        # keeps fleets reached target (appended if reached)
        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        for p, s in cars:
            time_to_target = (target-p) / s
            stack.append(time_to_target)

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)