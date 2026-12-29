def extract_json_fields(data: dict, fields: list[str]) -> dict:
  
  result = {}
  
  for field in fields: #["order_id", "customer.address.city", "total_cents"]
    curr = data #top level dict
    for key in field.split("."): #"customer"
      if isinstance(curr, dict) and key in curr:
        curr = curr[key]
        
      else:
        curr = None
   
    result[field] = curr

  return result
