def unflatten(flat: dict) -> dict:

  result = {}
  
  for key, value in flat.items():
    parts = key.split(".") #status, order, id, customer, name, country
    curr = result
    
    for part in parts[:-1]:
      
      if part not in curr:
        curr[part] = {}
      curr = curr[part]
      
    curr[parts[-1]] = value
  
  return result
    
    
      







  return
