maqsad = int(input())
jami = 0
kun = 0
while True:
    pul = int(input())
    jami += pul
    kun += 1
    if jami >= maqsad:
        break
print(kun)