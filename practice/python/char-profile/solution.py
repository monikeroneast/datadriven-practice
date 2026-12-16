def char_freq(s):
  
  count = {} #empty dict
  
  for ch in s:
    if ch not in count:
      count[ch] = 0
    
    count[ch] += 1

  return count
