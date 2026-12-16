def align_columns(left, right) -> list:
    
    result = [] #empty list to store the result
    #Concept for forward filling in DE
    last_left = None
    last_right = None
    #check the length of the longer list as it will traverse till then
    max_len = max(len(left), len(right))
    
    for i in range(max_len):
      if i < len(left): #the index will progress till the end of the list length
        last_left = left[i]
      if i < len(right): #the index will progress till the end of the list length
        last_right = right[i]
      
      result.append([last_left, last_right])
      
    return result
