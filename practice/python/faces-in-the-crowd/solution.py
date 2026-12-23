def new_faces(daily_visitors):
  
  seen = set() #stores the unique visitors
  new_visitor_count = [] #stores the count of the unique visitors
  
  for visitors in daily_visitors:
    last_seen_count = len(seen) #count of last seen visitors 
    seen.update(visitors)
    new_visitor_count.append(len(seen) - last_seen_count)
    
  #print(new_visitor_count)
  return new_visitor_count
  
