def is_strong_password(password: str) -> bool:
  
  has_upper = has_lower = has_digit = has_special = False
  special = "!@#$%^&*"
  
  if len(password) != 8:
    return False
  
  for ch in password: #Tr4il#Mx
    
    if ch.isupper():
      has_upper = True
      
    elif ch.islower():
      has_lower = True
      
    elif ch.isdigit():
      has_digit = True
      
    elif ch in special:
      has_special = True
    
    else: # _, ,?
      return False
    
  return has_upper and has_lower and has_digit and has_special
    
