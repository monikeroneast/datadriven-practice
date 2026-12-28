def is_perfect_number(n: int) -> bool:
  
  is_perfect = False
  sum = 0
  for divisor in range(1, n):
    if n % divisor == 0:
      sum += divisor
      
      if sum == n:
        is_perfect = True

  return is_perfect
