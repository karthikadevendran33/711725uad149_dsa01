def climb_stairs(n, memo=None):
    if memo is None:
        memo = {}
    # base cases: 1 step -> 1 way, 2 steps -> 2 ways
    # if n is in memo, return it
    # otherwise work it out, store it in memo, and return it
    if n <= 2:
        return n
    if n in memo:
        return memo[n]

    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)

    return memo[n]


print(climb_stairs(2))
print(climb_stairs(3))
print(climb_stairs(5))
