def is_valid_ipv4(ip: str) -> bool:
  
  #0000.0000.0000.0000
  parts = ip.split(".") #parts = ['172', '16', '01', '5'] 
  
  if len(parts) != 4:
    return False
  
  for part in parts:
    if not part.isdigit(): #123.45.67.a
      return False
    
    if len(part) > 1 and part[0] == "0": #172.16.01.5
      return False
    
    num = int(part)
    if not (0 <= num <= 255):
      return False
      
  return True
