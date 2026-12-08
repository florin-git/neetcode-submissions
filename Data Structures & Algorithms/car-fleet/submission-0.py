class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        

        cars = [(p, s) for p, s in zip(position, speed)]
        cars.sort(key=lambda x: -x[0])
        stack = []

        for c in cars:
            if not stack:
                stack.append(c)
                continue

            step = (target - c[0]) / c[1]
            prev_step = (target - stack[-1][0]) / stack[-1][1]

            if step > prev_step:
                stack.append(c)

        return len(stack)