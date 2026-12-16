def is_anagram(s, t):
  if len(s) != len(t):
    return False
  count = {}
  for i in s:
    count[i] = count.get(i,0) + 1
  for i in t:
    if i not in count:
      return False
    count[i] = count[i] - 1
    if count[i] < 0:
      return False
  return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
