from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from sqlite3 import Error
from werkzeug.utils import secure_filename
import re
import os
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import tensorflow as tf

# # Custom BatchNormalization layer with modified deserialization
# class CustomBatchNormalization(tf.keras.layers.BatchNormalization):
#     @classmethod
#     def from_config(cls, config):
#         if 'axis' in config:
#             config['axis'] = int(config['axis'][0])  # Convert the first element of the list to an integer
#         return super().from_config(config)

# # Function to fix BatchNormalization layer configuration
# def fix_batch_norm_config(config):
#     if 'axis' in config:
#         config['axis'] = int(config['axis'][0])  # Convert the first element of the list to an integer
#     return config

# # Load the model
# model_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5'

# # Load the model with custom BatchNormalization layer
# model = tf.keras.models.load_model(model_path, custom_objects={'BatchNormalization': CustomBatchNormalization})

# # Fix BatchNormalization layer configuration
# model_config = model.get_config()
# for layer in model_config['layers']:
#     class_name = layer['class_name']
#     if class_name == 'BatchNormalization':
#         layer['config'] = fix_batch_norm_config(layer['config'])

# # Reconstruct the model
# model = tf.keras.models.model_from_config(model_config)



# import tensorflow as tf

# # Function to fix BatchNormalization layer configuration during deserialization
# def fix_batch_norm_config(config):
#     if 'axis' in config:
#         config['axis'] = int(config['axis'][0])  # Convert the first element of the list to an integer
#     return config

# # Custom object loader with modified BatchNormalization deserialization
# def custom_object_loader(module_name, object_name):
#     if module_name == 'tensorflow.keras.layers.normalization' and object_name == 'BatchNormalization':
#         return tf.keras.layers.BatchNormalization
#     return None

# # Load the model with custom object loader
# model_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5'
# model = tf.keras.models.load_model(model_path, custom_objects={'BatchNormalization': tf.keras.layers.BatchNormalization}, object_loaders={'': custom_object_loader})

# # Fix BatchNormalization layer configuration
# model_config = model.get_config()
# for layer in model_config['layers']:
#     class_name = layer['class_name']
#     if class_name == 'BatchNormalization':
#         layer['config'] = fix_batch_norm_config(layer['config'])

# # Reconstruct the model
# model = tf.keras.models.model_from_config(model_config)





# # Function to fix BatchNormalization layer configuration during deserialization
# def fix_batch_norm_config(config):
#     if 'axis' in config:
#         config['axis'] = int(config['axis'][0])  # Convert the first element of the list to an integer
#     return config

# # Custom BatchNormalization class
# class CustomBatchNormalization(tf.keras.layers.BatchNormalization):
#     def get_config(self):
#         config = super().get_config()
#         return fix_batch_norm_config(config)

# # Load the model
# model_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5'
# model = tf.keras.models.load_model(model_path, custom_objects={'BatchNormalization': CustomBatchNormalization})



# import tensorflow_hub as hub

# model = tf.keras.Sequential([
#     hub.KerasLayer(r"C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5")
# ])
# #model.build(<input_shape>)



model = tf.keras.models.load_model(r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5')