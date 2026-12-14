def detect_outliers(values: list, k: float) -> list:
  m = sum(values)/len(values)
  idx = []
  for i in range(len(values)):
    if values[i] > k*m:
      idx.append(i)
  return sorted(idx)
