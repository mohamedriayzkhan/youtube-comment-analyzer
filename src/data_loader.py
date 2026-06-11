import pandas as pd


class DataLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):
        """
        Load CSV dataset
        """
        try:
            df = pd.read_csv(self.file_path)
            print("Dataset Loaded Successfully")
            return df

        except FileNotFoundError:
            print(f"File Not Found: {self.file_path}")

        except Exception as e:
            print(f"Error: {e}")

        return None

    def dataset_info(self, df):
        """
        Display Dataset Information
        """
        print("\nDataset Shape:")
        print(df.shape)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

    def missing_values(self, df):
        """
        Check Missing Values
        """
        print("\nMissing Values:")
        print(df.isnull().sum())

    def duplicate_values(self, df):
        """
        Check Duplicate Records
        """
        duplicates = df.duplicated().sum()

        print("\nDuplicate Rows:")
        print(duplicates)

    def show_head(self, df, rows=5):
        """
        Display First Rows
        """
        print("\nDataset Preview:")
        print(df.head(rows))