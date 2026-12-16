def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    # push opening brackets; a closing bracket must match the top
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)

    return not stack


for s in ["()", "()[]{}", "(]", "([)]", "{[]}"]:
    print(is_valid(s))
