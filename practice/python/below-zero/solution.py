def warmest_reading(temps):
  
  max_temp = None
  
  for num in temps:
    if num is None:
      continue
    
    if max_temp is None or num > max_temp:
      max_temp = num
  
  return max_temp
