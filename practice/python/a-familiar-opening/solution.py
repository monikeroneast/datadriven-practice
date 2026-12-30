def find_sequels(titles: list[str]) -> list[str]:
  
  sequels = [] #list to store the titles
  
  for title in titles:
    for other in titles:
      if len(other) < len(title) and title.startswith(other):
        sequels.append(title)
        
        break
  
  return sequels
