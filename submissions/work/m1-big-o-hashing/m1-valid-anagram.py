def is_anagram(s, t):
    if len(s) != len(t):
        return False

    counts = {}

    # Count letters in s
    for letter in s:
        counts[letter] = counts.get(letter, 0) + 1

    # Subtract letters in t
    for letter in t:
        if letter not in counts:
            return False

        counts[letter] -= 1

        if counts[letter] < 0:
            return False

    return True


print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False