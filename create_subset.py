import json
from tqdm import tqdm

def create_subset(input_path, output_path, max_records=50000):
    print(f"Creating subset of {max_records} records from {input_path}...")
    valid_count = 0
    
    with open(input_path, 'r', encoding='utf-8') as f_in, \
         open(output_path, 'w', encoding='utf-8') as f_out, \
         tqdm(total=max_records, desc="Processing") as pbar:
         
        for line in f_in:
            line_stripped = line.strip()
            
            # Skip empty lines
            if not line_stripped:
                continue
                
            try:
                # Test if it's valid JSON
                json.loads(line_stripped)
                f_out.write(line_stripped + '\n')
                valid_count += 1
                pbar.update(1)
                
                if valid_count >= max_records:
                    break
            except json.JSONDecodeError:
                continue
                
    print(f"\nDone! Saved {valid_count} records to {output_path}")

if __name__ == "__main__":
    input_file = "archive/Medical_Domain_Corpus.jsonl"
    output_file = "archive/Medical_Domain_Corpus_50k.jsonl"
    create_subset(input_file, output_file, 50000)
