def most_frequent(lst):
  #use dict for frequency count as it preserves the order
  freq_count = {} #empty dict
  
  for ele in lst:
    freq_count[ele] = freq_count.get(ele, 0) + 1 #default the count at dict[key] as 0 and increment by 1
    
  max_count = 0
  max_appear_ele = None
  
  for item, value in freq_count.items():
    if value > max_count:
      max_count = value
      max_appear_ele = item
     
       
  return max_appear_ele
