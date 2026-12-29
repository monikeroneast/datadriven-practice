def reverse_each_word(sentence):
  
  words = sentence.split(" ") #words = data pipeline move
  
  rev_words = []
  for word in words: #word = words[0] = data
    rev_word = word[::-1] # word[0][0] = d
    rev_words.append(rev_word)
  
  return " ".join(rev_words)
