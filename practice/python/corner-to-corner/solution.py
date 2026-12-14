def extract_diagonal(cells: list, size: int) -> list:
  diagonal = []
  for i in range(size):
    index = i * size + i
    diagonal.append(cells[index])
  return diagonal
