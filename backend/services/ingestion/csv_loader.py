import pandas as pd
import io
import logging

logger = logging.getLogger(__name__)

def load_csv(file):
    """
    Load a CSV file into a pandas DataFrame.

    Parameters:
    file_path (str): The path to the CSV file.

    Returns:
    pd.DataFrame: The loaded DataFrame.
    """
    try:
        print(file)
        # logger.info(f"Loading CSV file: {file.filename}")
        string_data = file.decode("utf-8")
        df = pd.read_csv(io.StringIO(string_data))
        return {
            'status': 201,
            'message': 'Data uploaded successfully.',
            'data': 
                {
                    'data': df.head().to_dict(orient="records"), 
                    'column_names': df.columns.tolist(), 
                    'rows': df.shape[0], 
                    'columns': df.shape[1]
                }
            
        }
    except Exception as e:
        logger.error(f"Error loading CSV file: {e}")
        return None