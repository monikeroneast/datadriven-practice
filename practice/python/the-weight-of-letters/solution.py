import string

def convert_string_mapping(s: str) -> int:

  alphabet = string.ascii_lowercase
  
  score = 0
  
  for char in s.lower():
    if char in alphabet:
      score += alphabet.index(char) + 1
  
  return score
      
