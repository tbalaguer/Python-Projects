
'''  Code below allows you to merge the data from multiple excel sheets into a single one '''

import pandas as pd 

# Input 
File_path = 'C:/LOCATION/'
File_location = 'S&P500-2023-04-17_To_2024-04-16.xlsx'
File_Name = 'S&P500-2023-04-17_To_2024-04-16_merged.xlsx'

# Load all sheets into a dictionary
xls_dict = pd.ExcelFile(File_path + File_location)
sheet_names = xls_dict.sheet_names

# Read each sheet into a DataFrame
dfs = [pd.read_excel(xls_dict, sheet_name=sheet) for sheet in sheet_names]

# Merge all DataFrames into one, aligning by column names
merged_df = pd.concat(dfs, ignore_index=True, sort=False)

# Output: save the new Excel file (this step may take a while depending on data size)
merged_df.to_excel(File_path + File_Name, index=False)



# In[ ]:
    
'''  Code below allows you to split the data into different sheets on by 'Name'  '''

#! pip install xlsxwriter # install xlsxwriter if needed
import pandas as pd

# Read the Excel file
File_path = 'C:/LOCATION/'
input_file = 'S&P500-2023-04-17_To_2024-04-16_merged.xlsx'
output_file = 'S&P500-2023-04-17_To_2024-04-16_split.xlsx'

df = pd.read_excel(File_path + input_file) # Read the data

# Output: save the new Excel file (this step may take a while depending on data size)
with pd. ExcelWriter(File_path + output_file, engine='xlsxwriter') as writer:
    # Group by 'Name' and write each group to a separate sheet
    for name, group_df in df. groupby('Name'):
        # Clean sheet name (max 31 chars, no special characters)
        sheet_name = str(name)[:31].replace('/', '-').replace('\\', '-').replace('?', '').replace('*', '').replace('[', '').replace(']', '')
        group_df.to_excel(writer, sheet_name=sheet_name, index=False)