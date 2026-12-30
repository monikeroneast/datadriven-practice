def partition_by(records, key):
  
  result = {}
  
  for record in records:
    result.setdefault(record[key], []).append(record)

  return result
