def filter_odd_digits(s: str) -> str:
  return "".join(ch for ch in s if int(ch)%2 != 0)
  
