def rotate_left(lst, k):

  result = [] #to hold the result

  if not lst:
    return []
  
  k = k % len(lst) #to check no of rotations
  result = lst[k:] + lst[:k]

  return result
