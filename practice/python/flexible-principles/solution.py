def safe_cast(value, type_name):
  
  try:
    if type_name == "int":
      return int(value)
    elif type_name == "float":
      return float(value)
    elif type_name == "bool":
      return bool(value)
    else:
      return None
  except (ValueError, TypeError):
      return None
