def parse_log(line):
  
  result = {}
  
  for word in line.split(" ", 2):
    if "level" not in result:
      result["level"] = word
      
    elif "timestamp" not in result:
      result["timestamp"] = word
      
    else:
      result["message"] = word
    
  return result

  
