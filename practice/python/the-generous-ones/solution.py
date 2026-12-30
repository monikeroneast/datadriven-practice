def biggest_tipper(user_ids: list[str], tips: list[float]) -> str:
  
  ids_tips = {}
  
  for ids, tip in zip(user_ids, tips):
    ids_tips[ids] = ids_tips.get(ids, 0) + tip
  
  return min(ids_tips, key = lambda ids: (-ids_tips[ids], ids))
