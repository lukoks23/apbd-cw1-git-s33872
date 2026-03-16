def CalculateAverage(list):
    print("Calculated Average")
    sum = 0
    for i in list:
        sum = sum + i
    return sum / len(list)
def CalculateMax(list):
    return max(list)
def CalculateMin(list):
    return min(list)


print("Hello There!")
print("Nice to meet you")
tab = [1,2,3,4,5]
print(tab)
print(CalculateAverage(tab))
print(CalculateMax(tab))
print(CalculateMin(tab))