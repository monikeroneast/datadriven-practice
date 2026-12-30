def lag(values: list) -> list:
  
  lag_list = [] #list to store the output
  if not values:
    return []
  
  lag_list.append(None)
  for i in range(1, len(values)):
    lag_list.append(values[i - 1])
  
  return lag_list
