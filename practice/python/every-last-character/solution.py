def char_frequency(text):
  # Define a CharFrequency class whose constructor builds a frequency
  # map of text's characters (ignoring spaces), and whose get_counts()
  # returns [char, count] pairs sorted alphabetically by char.
  # Construct it and return its sorted counts.
  class CharFrequency:
    def __init__(self, text: str): #build the frequency map
      self.freq = {}
      for ch in text:
        if ch != " ":
          self.freq[ch] = self.freq.get(ch, 0) + 1
      
    def get_counts(self) -> list:
      self.char_count = []
      for key, value in self.freq.items():
        self.char_count.append([key, value])
      return sorted(self.char_count)
    
  return CharFrequency(text).get_counts()
