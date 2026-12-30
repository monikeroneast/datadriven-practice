def earliest_partners(amounts, target):
  
  earliest_index = {}
  result = []
  for i, amount in enumerate(amounts):
    partner = target - amount
     
    #check the existence of the partner in the dict before adding
    if partner in earliest_index:
      result.append(earliest_index[partner])
    else:
      result.append(-1)
  
    #check each element of the original list if it belongs to the dict and create one if it doesn't
    if amount not in earliest_index:
      earliest_index[amount] = i
    
  return result
