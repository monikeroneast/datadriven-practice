def most_frequent(items: list) -> list:
  
  if not items:
    return []
  
  counts = {}
  max_count_list = []
  
  for item in items:
    counts[item] = counts.get(item, 0) + 1
    
  max_count = max(counts.values())
  
  for key, value in counts.items():
    if value == max_count:
      max_count_list.append(key)
  
  return sorted(max_count_list)
