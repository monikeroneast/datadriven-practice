def longest_prefix(patterns):
  
  prefix = []  #to store the matching chars
  
  for chars in zip(*patterns): #"da?a_lake","dat?_load","?ata_link" -> (d, d, ?)
    char_set = set()
    for ch in chars: #(d, d, ?)
      if ch != "?":
        char_set.add(ch) #char_set is a set char_set = set()
        
    if len(char_set) > 1: #to traverse to the next ch
      break
      
    if char_set:
      prefix.append(char_set.pop())
    else:
      prefix.append("?")
              
  return "".join(prefix)
