def group_by_char_set(words: list[str]) -> list[list[str]]:
  groups = {}
  
  for word in words:
    key = frozenset(word)
    if key not in groups:
      groups[key] = []
    
    groups[key].append(word)
    
  return list(groups.values())
