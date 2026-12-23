def detect_outliers(values: list, k: float) -> list:
  m = sum(values)/len(values)
  threshold = k*m
  
  outliers = []
  for i in range(len(values)):
    if values[i] > threshold:
      outliers.append(i)
      
  return outliers
