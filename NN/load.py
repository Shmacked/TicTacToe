import torch
from NN.model import TTT_Model

def load_model(model_path):
    model = TTT_Model()
    model.load_state_dict(torch.load(model_path))
    return model