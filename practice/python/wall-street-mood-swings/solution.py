def analyze_ticker(lines: list[str], ticker: str) -> dict:
  
  max_date = ""
  max_range = -1.0
  total_volume = 0.0
  count = 0
  
  for line in lines:
    date, sym, _, high, low, _, volume = line.split(",")
    
    if sym != ticker:
      continue
    
    daily_range = float(high) - float(low)
    if daily_range > max_range:
      max_range = daily_range
      max_date = date
    
    total_volume += int(volume)
    count += 1
      
  avg_volume = total_volume/ count if count > 0 else 0
  
  if count == 0:
    return {}
  
  return {
    "max_range": round(max_range, 2),
    "max_range_date": max_date,
    "avg_volume": round(avg_volume, 2)
  }
