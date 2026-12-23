def group_averages(data):
  
  avg_dict = {} #empty dict
  
  for ele in data:
    key = ele[0]
    value = ele[1]
    if key not in avg_dict:
      avg_dict[key] = []
    
    avg_dict[key].append(value)
    
  for key, value in avg_dict.items():
    avg_dict[key] = sum(value)/len(value)

  return avg_dict
