def pivot_table(records):

  result = {}
  
  for record in records: #col: apples, row: north, val: 12
    
    row = record["row"]
    col = record["col"]
    val = record["val"]
  
    if row not in result:
      result[row] = {}
      
    result[row][col] = val
      
  return result
