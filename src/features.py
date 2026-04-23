from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline

def get_preprocessing_pipeline(config):
    """
    Creates a reusable pipeline for scaling numbers and encoding categories.
    """
    num_cols = config['features']['numerical']
    cat_cols = config['features']['categorical']

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_cols),
            ('cat', OneHotEncoder(handle_unknown='ignore'), cat_cols)
        ]
    )
    
    return preprocessor