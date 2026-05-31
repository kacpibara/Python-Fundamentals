pesel1 = "86031576257"
pesel2 = "01280794821"

rr1 = pesel1[0:2]
mm1 = pesel1[2:4]
dd1 = pesel1[4:6]

rr2 = pesel2[0:2]
mm2 = pesel2[2:4]
dd2 = pesel2[4:6]

print(f"PESEL 1: {dd1}-{mm1}-{rr1}")
print(f"PESEL 2: {dd2}-{mm2}-{rr2}")

gender1 = "Man" if int(pesel1[9]) % 2 == 0 else "Woman"
gender2 = "Man" if int(pesel2[9]) % 2 == 0 else "Woman"

print(f"PESEL 1: {gender1}")
print(f"PESEL 2: {gender2}")