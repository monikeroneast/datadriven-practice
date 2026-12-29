def prefix_based_word_replacement(roots: list[str], sentence: str):
  
  result = []
  
  words = sentence.split(" ") #"the", "cattle", "was"
  roots.sort(key = len)
  
  for word in words: #the sentence
    for root in roots: #the list
      if word.startswith(root): #cattle starts with cat
        word = root 
        break
    
    result.append(word)
    
  return " ".join(result)
