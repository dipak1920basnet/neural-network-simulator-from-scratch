import numpy as np 

def Neuron(X,w,b):
    # get the dot product. 
    z = np.dot(X,w) + b
    return z