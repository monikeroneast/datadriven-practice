def square_list(values: list) -> list:
  
  squared = [] #empty list
  if not values:
    return []
  
  '''for value in values:
    squared.append(value ** 2)
  '''
  squared = [value ** 2 for value in values]
  
  return squared
