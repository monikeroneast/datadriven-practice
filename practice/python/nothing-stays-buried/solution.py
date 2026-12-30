def the_deep_config(config: dict):
  
  result = {} #dict to hold the answer
  
  def flatten(curr_dict, prefix = ""):
    for key, value in curr_dict.items():
      if prefix:
        new_key = f"{prefix}.{key}"
      else:
        new_key = key
      
      if isinstance(value, dict):
        flatten(value, new_key)  
      else:
        result[new_key] = value
  
  flatten(config)   
  return result
