def is_valid_email(email: str) -> bool:
  #jailalita18@gmail.com
  
  parts = email.split("@") #jailalita18 gmail.com
  
  if len(parts) != 2:
    return False
  
  local, domain = parts
  
  if not local or "." not in domain:
    return False
  
  left, right = domain.split(".", 1) #gmail.com -> gmail com
 
  return bool(left) and bool(right)
