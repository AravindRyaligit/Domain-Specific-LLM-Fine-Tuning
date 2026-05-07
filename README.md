# Domain-Specific LLM Fine-Tuning

This repository contains scripts and notebooks for fine-tuning a Large Language Model (LLM) on a domain-specific dataset (specifically, a medical domain corpus). It demonstrates the end-to-end process of preparing a dataset, performing exploratory data analysis, and fine-tuning a pre-trained model.

## Project Overview

The project fine-tunes the `emilyalsentzer/Bio_ClinicalBERT` model using Masked Language Modeling (MLM). It includes tools for handling large datasets efficiently by cleaning and sub-setting the data before training.

## Files and Structure

- **`clean_dataset.py`**: A utility script to clean the raw JSONL dataset by identifying and removing invalid or empty JSON lines.
- **`create_subset.py`**: A script to extract a smaller, specified subset (e.g., 50,000 records) from the main dataset. This is useful for faster experimentation and prototyping.
- **`eda.ipynb`**: A Jupyter Notebook for Exploratory Data Analysis (EDA), allowing you to understand the characteristics and distribution of the medical corpus.
- **`finetune.py`**: The primary training script. It loads a prepared subset of the dataset (e.g., 10k records), tokenizes it, and fine-tunes the `Bio_ClinicalBERT` model using the Hugging Face `transformers` library.

## Getting Started

### Prerequisites

Ensure you have the necessary Python packages installed:
```bash
pip install transformers datasets tqdm jupyter
```

### Data Preparation

1. Place your raw dataset (e.g., `Medical_Domain_Corpus.jsonl`) inside an `archive/` directory.
2. Run the cleaning script to remove any malformed data:
   ```bash
   python clean_dataset.py
   ```
3. (Optional) Create a smaller subset for initial testing:
   ```bash
   python create_subset.py
   ```

### Training

To begin fine-tuning the model, execute the `finetune.py` script. The script is configured to use Masked Language Modeling (MLM):
```bash
python finetune.py
```
The trained model checkpoints will be saved in the `./biomed_mlm` directory.
