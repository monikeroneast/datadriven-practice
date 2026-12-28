def parse_log(line):
  
  result = {}
  keys = ("level", "timestamp", "message")
  
  words = line.split(" ", 2)
  
  for key, value in zip(keys, words):
    result[key] = value
    
  return result

  
