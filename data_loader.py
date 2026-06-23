import pandas as pd
import logging
import os
from config import APP_CONFIG

logger = logging.getLogger(__name__)

class DataLoader:
    """Load data from CSV files"""
    
    def __init__(self, data_folder=APP_CONFIG['data_folder']):
        self.data_folder = data_folder
        self.loaded_data = {}
    
    def load_csv(self, filename):
        """Load CSV file into DataFrame"""
        try:
            filepath = os.path.join(self.data_folder, filename)
            
            if not os.path.exists(filepath):
                logger.error(f"File not found: {filepath}")
                return None
            
            df = pd.read_csv(filepath)
            logger.info(f"Successfully loaded {filename} with {len(df)} rows")
            self.loaded_data[filename] = df
            return df
        except Exception as e:
            logger.error(f"Error loading {filename}: {e}")
            raise
    
    def load_all_files(self, filenames):
        """Load multiple CSV files"""
        all_data = {}
        for filename in filenames:
            all_data[filename] = self.load_csv(filename)
        return all_data
    
    def get_data_stats(self, dataframe, filename):
        """Get statistics about loaded data"""
        stats = {
            'filename': filename,
            'rows': len(dataframe),
            'columns': len(dataframe.columns),
            'columns_list': list(dataframe.columns),
            'dtypes': dataframe.dtypes.to_dict(),
            'missing_values': dataframe.isnull().sum().to_dict()
        }
        return stats
    
    def display_sample(self, dataframe, rows=5):
        """Display sample data"""
        return dataframe.head(rows)
