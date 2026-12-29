def diagonal_sum(matrix: list) -> int:
  
  n = len(matrix)
  total = 0
  
  for i in range(0, n):
    total += matrix[i][i] #main diagonal
    total += matrix[i][n - 1 - i] #anti diagonal
    
  if n % 2 == 1: #n is odd like 3, duplicate element in the diagonal
    total -= matrix[n//2][n//2]

  return total
