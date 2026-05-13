from network import Dense

def ForwardPass(X,n):
    result = [0]*n
    for i in range(n):
        activations = input("Enter the activation\n1) sigmoid \n2)relu")
        
        while True:
            try:
                unit = input("Enter the unit: \n")
                unit = int(unit)
            except TypeError:
                print("Enter the unit in number")
                continue
            break
        if result[i] == 0:
            result[i] = Dense(X,unit,activation=activations)
        result[i] = Dense(result[i-1],unit,activations)
    return result[-1]
