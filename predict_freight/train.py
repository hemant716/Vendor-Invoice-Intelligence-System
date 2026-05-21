import joblib
from pathlib import Path

from data_preprocessing import load_vendor_invoice_data,prepare_features,split_data
from model_evaluation import (
    train_linear_regression,
    train_decission_tree,
    train_random_forest,
    evaluate_model
)

def main():
    db_path = r"W:\Eng project\Data science\Invoice-intelligence\Data\inventory.db"
    model_dir=Path("models")
    model_dir.mkdir(exist_ok=True)

    #Load data
    df=load_vendor_invoice_data(db_path)


    #prepare data
    X,y= prepare_features(df)
    X_train,X_test,y_train,y_test=split_data(X,y)

    #train models
    lr_model=train_linear_regression(X_train,y_train)
    dt_model=train_decission_tree(X_train,y_train)
    rf_model=train_random_forest(X_train,y_train)

    #Evaluation model
    results=[]
    results.append(evaluate_model(lr_model,X_test,y_test,"Linear Regression"))
    results.append(evaluate_model(dt_model,X_test,y_test,"Dession Tree Regression"))
    results.append(evaluate_model(rf_model,X_test,y_test,"Random forest Regression"))

    #selaect best model(lowest MAE)
    best_model_info=min(results,key=lambda x:x['mae'])
    best_model_name= best_model_info["model_name"]

   
    models = {
    "Linear Regression": lr_model,
    "Decision Tree Regression": dt_model,
    "Random Forest Regression": rf_model
      }

    best_model = models[best_model_name]

    #save best model
    model_path=model_dir / "predict_freight_model.pkl"
    joblib.dump(best_model,model_path)

    print(f"Best model saved : {best_model_name}")
    print(f"model path: {model_path}")





if __name__=="__main__":
    main()