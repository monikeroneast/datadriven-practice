def parse_log(line):
  
  level, timestamp, message = line.split(" ", 2)
  
  return {
    "level": level,
    "timestamp": timestamp,
    "message": message
  }


  
