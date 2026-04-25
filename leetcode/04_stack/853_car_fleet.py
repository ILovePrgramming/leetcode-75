"""LeetCode #853 — Car Fleet (Medium) | Stack
INTUITION: Sort by position desc. Compute time-to-target. If slower than fleet ahead → merge.
Time O(n log n), Space O(n)"""
def car_fleet(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)
    stack = []
    for pos, spd in cars:
        time = (target - pos) / spd
        if not stack or time > stack[-1]:
            stack.append(time)
    return len(stack)
if __name__ == "__main__":
    assert car_fleet(12, [10,8,0,5,3], [2,4,1,1,3]) == 3
    print("✓ All tests passed")
