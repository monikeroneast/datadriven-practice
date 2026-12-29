def rle_decode(encoded):
  
  result = []
  count = ""
  
  for ch in encoded:
    if ch.isdigit(): #3
      count += ch    #count= ["3"]
      
    else:
      result.append(ch * int(count)) #3
      count = ""

  return "".join(result)
