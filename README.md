# DGA Domain Heuristic Classifier

A lightweight, heuristic-based Python classifier that distinguishes Domain Generation Algorithm (DGA) domains from legitimate domains using Shannon entropy, character n-gram frequencies, and structural character ratios.

## Results (Test Set)
* **Precision (Flagged DGA):** ~95.3%
* **Missed DGA Rate:** ~36.6%
* **False Positive Rate:** ~3.1%

## Setup
To run the scripts, download the dataset CSV file from [chrmor/DGA_domains_dataset](https://github.com/chrmor/DGA_domains_dataset).

## Citation
Credit to the original authors of the dataset and their paper: [https://doi.org/10.1016/j.eswa.2020.114551](https://doi.org/10.1016/j.eswa.2020.114551).