import pandas as pd
import re


class TextPreprocessor:

    def __init__(self, dataframe, text_column):
        self.df = dataframe
        self.text_column = text_column

    def remove_null_values(self):
        self.df.dropna(inplace=True)
        print("✓ Null values removed")

    def remove_duplicates(self):
        self.df.drop_duplicates(inplace=True)
        print("✓ Duplicate rows removed")

    def convert_to_lowercase(self):

        self.df[self.text_column] = (
            self.df[self.text_column]
            .astype(str)
            .str.lower()
        )

        print("✓ Converted to lowercase")

    def remove_urls(self):

        self.df[self.text_column] = self.df[self.text_column].apply(
            lambda x: re.sub(r'http\S+|www\S+', '', x)
        )

        print("✓ URLs removed")

    def remove_special_characters(self):

        self.df[self.text_column] = self.df[self.text_column].apply(
            lambda x: re.sub(r'[^a-zA-Z\s]', '', x)
        )

        print("✓ Special characters removed")

    def remove_extra_spaces(self):

        self.df[self.text_column] = self.df[self.text_column].apply(
            lambda x: " ".join(x.split())
        )

        print("✓ Extra spaces removed")

    def preprocess(self):

        self.remove_null_values()
        self.remove_duplicates()
        self.convert_to_lowercase()
        self.remove_urls()
        self.remove_special_characters()
        self.remove_extra_spaces()

        return self.df

    def save_processed_data(self, output_path):

        self.df.to_csv(output_path, index=False)

        print(f"\n✓ Cleaned dataset saved at:\n{output_path}")