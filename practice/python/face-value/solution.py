def cast_to_int(values: list) -> list:
  
  result = []
  for element in values:
    if isinstance(element, bool):
      result.append(None)
      continue
    
    try:
      result.append(int(element))
    except(TypeError, ValueError):
      result.append(None)
  
  return result
