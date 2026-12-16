def group_events(events):
  
  result = {} #empty dict
  
  for event in events:
    key = event[0]
 
    if key not in result:
      result[key] = []
      
    result[key].append(event)
      
  return result
