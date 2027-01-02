class MessageFormatter:
  def sort_by_case(self, text):
    return sort_by_case(text)
  
def sort_by_case(text):
  
  lowercase = []
  uppercase = []
  others = []
  for char in text:
    if char.islower():
      lowercase.append(char)
    elif char.isupper():
      uppercase.append(char)
    else:
      others.append(char)
  
  return "".join(lowercase + uppercase + others)
  
