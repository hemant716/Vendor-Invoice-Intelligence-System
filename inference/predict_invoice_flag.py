import joblib
import pandas as pd
from pathlib import Path

MODEL_PATH = Path(r"W:\Eng project\Data science\Invoice-intelligence\models\predict_freight_model.pkl")


def load_model(model_path:str=MODEL_PATH):
    '''
    load training classifier model
    '''
    with open(model_path,"rb") as f:
        model=joblib.load(f)
    return model

def predict_invoice_flag(input_data):
    """
    predict invoice flag for new vwndore invoice

    
    parameters
    ----------
    input_data:dict

    returns
    --------
    pd.DataFrame with predicted  cost
   
    """
    model=load_model()
    input_df=pd.DataFrame(input_data)
    input_df['predicted_flag']=model.predict(input_df).round()
    return input_df


    