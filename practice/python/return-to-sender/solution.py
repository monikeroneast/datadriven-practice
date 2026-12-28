def is_valid_email(email: str) -> bool:
  
  parts = email.split("@")
  if len(parts) != 2:
    return False

  local, domain = parts
  if not local or "." not in domain:
    return False

  left, right = domain.split(".", 1)
  return bool(left) and bool(right)
