s = input()
a = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']

for k in a:
    s = s.replace(k, str(a.index(k)))

print(len(s))