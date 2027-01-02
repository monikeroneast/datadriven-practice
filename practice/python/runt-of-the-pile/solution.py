class Checkpoints:
  
  def __init__(self):
    self.reset()
    
  def reset(self): #initialize the stacks
    self.stack = []
    self.min_stack = []
    
  def add(self, value): #push()
    self.stack.append(value)
    if not self.min_stack: #if empty
      self.min_stack.append(value)
    else:
      self.min_stack.append(min(value, self.min_stack[-1]))
    
  def undo(self): #pop()
    if not self.stack:
      return None
    self.min_stack.pop() #why is this not checked?
    return self.stack.pop()
    
  def newest(self): #check the topmost element
    if self.stack:
      return self.stack[-1]
    else:
      return None
    # return self.stack[-1] if self.stack else None
    
  def is_empty(self):
    #if self.stack: #element exists
    #  return False
    #else:
    #  return True
    
    # return False if self.stack else True
    return not self.stack
    # return len(self.stack) == 0
  
  def lowest(self):
    if self.min_stack:
      return self.min_stack[-1]
    else:
      return None
    # return self.min_stack[-1] if self.min_stack else return None
    
def the_tail_end(operations):
  ch = Checkpoints() # create an object of the class
  results = []
  
  for op in operations:
    operation = op[0] #op = ["push", 5] & op[0] = ["push"], op[1] = [5]
    
    if operation == "push":
      results.append(ch.add(op[1]))
    
    elif operation == "peek":
      results.append(ch.newest())
    
    elif operation == "min":
      results.append(ch.lowest())
      
    elif operation == "pop":
      results.append(ch.undo())
      
    else:
      results.append(ch.is_empty())
      
  return results
