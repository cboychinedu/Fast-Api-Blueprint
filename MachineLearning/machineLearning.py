#!/usr/bin/env python3 

# Importing the necessary modules 
import time 
import os 
import joblib 
import numpy as np 
import tensorflow as tf 

# Setting the path to the root direcotry 
rootDir = "MachineLearning/models"

# Creating a class for handling the machine learning task 
class MachineLearning: 
    # Initializng the class 
    def __init__(self):
        # Getting the model path 
        self.modelPath = os.path.sep.join([rootDir, "model.joblib"])
        
    # Creating a method for printing the whole model 
    def printModelPath(self):
        # print the model path  
        print(self.modelPath)