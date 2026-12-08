

minutes = 2000
print(f'In {minutes} minutes there are: \n')

hours = minutes//60
days = hours//24

hours -= days * 24

minutes -= ((days * 24) * 60) + (hours*60)


print(f'Days: {days}')
print(f'Hours {hours}')
print(f'Minutes {minutes}')
