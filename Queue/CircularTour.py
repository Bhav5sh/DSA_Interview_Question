petrol = [6,7,4,10,6,5,1] 
distance = [5,6,7,8,6,4,10]
balance = 0
deficit = 0
start = 0
n = len(petrol)

for i in range(n):
    balance += petrol[i] - distance[i]
    # check tour is possible or not
    if balance < 0:
        deficit += balance
        start = i + 1
        balance = 0

if deficit + balance >= 0:
    print('circular tour is possible and starting point of petrol pump', start)
else:
    print('circular tour not possilbe', -1)
    
