count = int(input())
group = 0

for i in range(count):
    isgroup = True
    word = input()
    used = []
    for i in range(len(word)):
        if not word[i] in used:
                used.append(word[i])
        elif i != 0 and word[i-1] != word[i]:
            isgroup = False

    if isgroup:
         group = group + 1
print(group) 