import camelot
import json
import os

# Define the path to the PDF file
path = r"C:/Users/KumaranMrRemeshChemb/Documents/rough_note/Enrollment .pdf"

# Read all tables from the PDF
tables = camelot.read_pdf(path, pages='all')

# Create a directory to save the JSON files
output_dir = r"C:/Users/KumaranMrRemeshChemb/Documents/rough_note/tables_json"
os.makedirs(output_dir, exist_ok=True)

# Iterate over each table and save it as a separate JSON file
for i, table in enumerate(tables):
    # Convert the table to a dictionary
    table_dict = table.df.to_dict(orient='records')
    
    # Define the path for the JSON file
    json_path = os.path.join(output_dir, f"table_{i+1}.json")
    
    # Write the dictionary to a JSON file
    with open(json_path, 'w', encoding='utf-8') as json_file:
        json.dump(table_dict, json_file, ensure_ascii=False, indent=4)

print(f"All tables have been saved as JSON files in {output_dir}")
