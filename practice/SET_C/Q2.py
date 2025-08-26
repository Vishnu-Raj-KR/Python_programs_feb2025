def is_anagram(s, t):
    return sorted(s) == sorted(t)

# Sample Call
s = "anagram"
t = "nagaram"

if is_anagram(s, t):
    print(f'"{s}" and "{t}" are anagrams.')
else:
    print(f'"{s}" and "{t}" are NOT anagrams.')