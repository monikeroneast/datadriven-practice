def smallest_rearrangement(number):
  
  if number == 0:
    return 0
  digits = sorted(str(abs(number))) #1258
  
  if number < 0:
    digits.reverse()
    return -int("".join(digits))
 
  #if number > 0, and the first digit is 0, it has to be swapped with the
  #first non 0 digit
  if digits[0] == "0": #30210 00123 10023 
    for i in range(len(digits)):
      if digits[i] != "0":
        digits[0], digits[i] = digits[i], digits[0]
        break
    
  return int("".join(digits))
