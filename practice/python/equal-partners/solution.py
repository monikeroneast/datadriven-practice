def parse_log_lines(lines):
  
  result = [] #list to hold the result
  
  for line in lines:
    line_values = line.split() #'level=500', 'service=auth', 'status=200'
    
    line_dict = {}
    for line_value in line_values:
      key, value = line_value.split("=", 1)
      line_dict[key] = value
      
    result.append(line_dict)
    
  return result
