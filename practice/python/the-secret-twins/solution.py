def are_anagrams(s1, s2):
  
  freq1 = {}
  freq2 = {}
  
  for ch in s1.lower():
    freq1[ch] = freq1.get(ch, 0) + 1
  
  for ch in s2.lower():
    freq2[ch] = freq2.get(ch, 0) + 1
    
  if freq1 == freq2:
    return True
  
  return False
