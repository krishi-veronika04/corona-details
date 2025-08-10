from covid import Covid
virus = Covid()
x = input('enter the name :')
cases = virus.get_status_by_country_name(x)
for x in cases:
    print(x,':', cases[x])