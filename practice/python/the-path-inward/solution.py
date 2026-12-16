def nested_access(config, path):
  #Dictionaries
  curr = config #curr is a pointer reference to dic that behaves like a dict
  
  for key in path: #iterate through the keys in the path list
    if not isinstance(curr, dict) or key not in curr:
      return None
    
    curr = curr[key]

  return curr
