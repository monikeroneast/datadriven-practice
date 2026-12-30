def run_length_encode(s: str) -> str:
  
  result = []
  
  if not s:
    return ""
  
  count = 1
  
  for i in range(1, len(s)):
      
    if s[i] == s[i-1]: #one run starts
      count += 1
      
    elif s[i] != s[i-1]: #one run over
      result.append(f"{s[i-1]}{count}")
      count = 1 #reset the count for every run
      
  result.append(f"{s[-1]}{count}")
  
  return "".join(result)
    
