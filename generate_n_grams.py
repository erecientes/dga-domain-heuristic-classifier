from collections import Counter
import json
import csv

def add_total(path):
    total = 0
    with open(path, mode="r", encoding="utf-8") as file:
        data = json.load(file)

    for key in data.keys():
        total += data[key]
    data["total"] = total

    with open(path, mode="w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def generate_n_grams():
    bigrams = Counter()
    trigrams = Counter()

    with open("./data/sample_domains.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            fqdn = row["domain"]
            domain = fqdn[:fqdn.rfind(".")]

            bigrams.update("".join(bg) for bg in zip(domain, domain[1:]))
            trigrams.update("".join(tg) for tg in zip(domain, domain[1:], domain[2:]))

    filtered_bigrams = {bg: freq for bg, freq in bigrams.most_common() if freq > 5}
    filtered_trigrams = {tg: freq for tg, freq in trigrams.most_common() if freq > 3}

    with open("./data/bigrams.json", "w", encoding="utf-8") as file:
        json.dump(filtered_bigrams, file, indent=4)

    with open("./data/trigrams.json", "w", encoding="utf-8") as file:
        json.dump(filtered_trigrams, file, indent=4)
    
def main():
    generate_n_grams()

    add_total("./data/bigrams.json")
    add_total("./data/trigrams.json")


if __name__ == "__main__":
    main()