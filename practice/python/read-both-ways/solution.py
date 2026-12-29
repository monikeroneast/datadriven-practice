def find_palindromes(tokens):
  
  palindromes = []
  
  for token in tokens: #token = "refund", "Kayak!" kayak!
    word = "".join(ch.lower() for ch in token if ch.isalnum()) #alnum is !, @, #...
           
    if word and word == word[::-1]: # kayak kayak
      palindromes.append(token)
      
  return palindromes
