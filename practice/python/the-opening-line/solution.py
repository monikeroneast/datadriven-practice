def parse_csv_rows(lines):
  
  if not lines:
    return []
  
  result = [] #hold the result
  
  if lines:
    cols = lines[0].split(",")
    
    for i in range(1, len(lines)):
      values = lines[i].split(",")
      row_dict = dict(zip(cols, values))
      result.append(row_dict)
  
  result.sort(key=lambda row: row[cols[0]]) 
     
  return result
