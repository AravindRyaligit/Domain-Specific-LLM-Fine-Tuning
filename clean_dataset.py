import json
import os
from tqdm import tqdm

def clean_dataset(input_path, output_path):
    print(f"Cleaning {input_path}...")
    valid_count = 0
    invalid_count = 0
    
    file_size = os.path.getsize(input_path)
    
    with open(input_path, 'r', encoding='utf-8') as f_in, \
         open(output_path, 'w', encoding='utf-8') as f_out, \
         tqdm(total=file_size, unit='B', unit_scale=True, desc="Processing") as pbar:
         
        for line in f_in:
            pbar.update(len(line.encode('utf-8')))
            line_stripped = line.strip()
            
            # Skip empty lines
            if not line_stripped:
                invalid_count += 1
                continue
                
            try:
                # Test if it's valid JSON
                json.loads(line_stripped)
                f_out.write(line_stripped + '\n')
                valid_count += 1
            except json.JSONDecodeError:
                invalid_count += 1
                
    print(f"\nDone! Saved to {output_path}")
    print(f"Valid rows kept: {valid_count}")
    print(f"Invalid/empty rows removed: {invalid_count}")

if __name__ == "__main__":
    input_file = "archive/Medical_Domain_Corpus.jsonl"
    output_file = "archive/Medical_Domain_Corpus_cleaned.jsonl"
    clean_dataset(input_file, output_file)
