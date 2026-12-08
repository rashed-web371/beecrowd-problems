# get start and end time from user
start, end = map(int, input().split())

# calculate duration
duration = (end - start + 24) % 24
if duration == 0:
  duration = 24

# print result
print(f'O JOGO DUROU {duration} HORA(S)')
