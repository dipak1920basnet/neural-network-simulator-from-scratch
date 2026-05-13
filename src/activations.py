import numpy as np 
def sigmoid(z):
    f_wb= 1/(1+np.exp(-z))
    return f_wb

def relu(z):
    return max(0,z)