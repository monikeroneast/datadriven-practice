def longest_monotonic_run(arr: list[int]) -> int:
  
  if not arr:
    return 0
  
  dec = 1
  inc = 1
  max_run_len = 1
  
  for i in range(1, len(arr)):
    
    if arr[i] < arr[i-1]: #run decreases
      dec += 1
      inc = 1 #resets the increament
      
    elif arr[i] > arr[i-1]: #run increases
      inc += 1
      dec = 1 #resets the decreament
      
    else:
      dec +=1
      inc +=1
      
    max_run_len = max(max_run_len, dec, inc)
  
  return max_run_len
