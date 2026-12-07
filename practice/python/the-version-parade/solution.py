def the_version_parade(versions: list[str]):
  return sorted(versions, key = lambda v: tuple(map(int, v.split('.'))))  
