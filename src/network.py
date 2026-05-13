from activations import sigmoid, relu
import numpy as np 
from neuron import Neuron
activation_function = {
    "sigmoid":sigmoid,
    "relu":relu
}

def Dense(X:np.array, unit:int,activation:str):
    activation = activation.lower()
    w = np.zeros(X.shape()[-1])
    b = 0
    z = Neuron(X,w,b)
    
    # the initial state of the output before applying activations 
    result = [z]*unit

    if activation == "linear":
        return result
    
    available_activations = activation_function.keys()
    try:
        for i in unit:
            # apply activations and update the results
            result[i] = activation_function[activation](z)
    except KeyError:
        print("Activation unavailable","available activations:: ", available_activations)
    return result

