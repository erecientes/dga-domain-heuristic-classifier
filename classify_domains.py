from collections import Counter
from math import log2
from csv import DictReader
import json

VOWELS = ['a', 'e', 'i', 'o', 'u']

# Load n_gram data once, only
with open("./data/bigrams.json", mode="r", encoding="utf-8") as file:
    BIGRAM_DATA = json.load(file)

with open("./data/trigrams.json", mode="r", encoding="utf-8") as file:
    TRIGRAM_DATA = json.load(file)

def shannon_entropy(string: str):
    '''Calculate Shannon Entropy: ∑(P_i * log2(P_i))'''
    counts = Counter(string)
    entropy = 0
    length = len(string)

    for char in counts:
        probability = counts[char] / length
        entropy -= probability * log2(probability)

    return entropy


def n_gram_freqs(string: str):
    '''Determine frequency for bi and trigrams'''
    bigrams = Counter()
    trigrams = Counter()

    domain = string[:string.rfind(".")]

    bigrams.update("".join(bg) for bg in zip(domain, domain[1:]))
    trigrams.update("".join(tg) for tg in zip(domain, domain[1:], domain[2:]))

    n_grams = {"bi": {"data": BIGRAM_DATA, "counter": bigrams, "acc": 0, "freq": 0.0}, 
               "tri": {"data": TRIGRAM_DATA, "counter": trigrams, "acc": 0, "freq": 0.0}}
    for type in n_grams:
        for n_gram in n_grams[type]["counter"]:
            try:
                n_grams[type]["acc"] += n_grams[type]["data"][n_gram]
            except:
                n_grams[type]["acc"] += 1
        n_grams[type]["freq"] = n_grams[type]["acc"] / n_grams[type]["data"]["total"] / len(string)
        
    return (n_grams["bi"]["freq"], n_grams["tri"]["freq"])


def vowels_freq(string: str):
    '''Determine the frequency of vowels in a string'''
    total = 0
    for char in string:
        if char in VOWELS:
            total += 1
    return total / len(string)


def consec_consonants_freq(string: str):
    '''Determine the maximum consecutive number of consonants relative to the length of a string'''
    curr = max = 0
    for char in string:
        if char in VOWELS or char in ["-", "."] or char.isnumeric():
            curr = 0
        else:
            curr += 1
            if curr > max:
                max = curr

    return max / len(string)


def transitions_freq(string: str):
    '''Determine the frequency of char transitions in a string'''
    count = 0
    for i in range(1, len(string)):
        if string[i] in VOWELS:
            if not string[i - 1] in VOWELS:
                count += 1
        elif string[i].isnumeric():
            if not string[i - 1].isnumeric():
                count += 1
        elif string[i] in ["-", "."]:
            if not string[i - 1] in ["-", "."]:
                count += 1
        elif string[i].isalpha():
            if not string[i - 1].isalpha() or string[i - 1] in VOWELS:
                count += 1

    return count / (len(string) - 1)


def decide(entropy: float, length: int, bigram_freq: float, trigram_freq: float, vowel_freq: float, consec_consonant_freq: float, transition_freq: float):
    '''Make a heuristic based decision'''
    score = 0
    minimum_score = 13

    # Avg DGA entropy: 3.204779034646934
    # Avg Real entropy: 2.919739840546498
    
    decision_entropy = 2.661226
    if entropy > decision_entropy:
        decide.entropy += 1
        score += 3

    # Avg DGA length: 14.634793491864832
    # Avg Real length: 11.417977528089887
    decision_length = 11
    if length > decision_length:
        decide.length += 1
        score += 5

    # Avg real bg freq: 0.0023367446097304085
    # Avg dga bg freq: 0.0014855116346312168
    decision_bg_freq = 0.001424
    if bigram_freq < decision_bg_freq:
        decide.bigram_freq += 1
        score += 2

    # Avg dga tg freq: 0.00011904059636792177
    # Avg real tg freq: 0.0002553127489646805
    decision_tg_freq = 0.00015
    if trigram_freq < decision_tg_freq:
        decide.trigram_freq += 1
        score += 4

    # Avg dga vowels: 0.26805719377788806
    # Avg real vowels: 0.3575485741593411
    decision_vowel_freq = 0.117647
    if vowel_freq < decision_vowel_freq:
        decide.vowel_freq += 1
        score += 2

    # Avg real consec consonants freq: 0.25571948354556573
    # Avg dga consec consonants freq: 0.3662803762049986
    decision_consec = 0.190476
    if consec_consonant_freq > decision_consec:
        decide.consec_consonant_freq += 1
        score += 3

    # Avg real transition freq: 0.6894393813414768
    # Avg dga transition freq: 0.49853338614127257
    decision_transition = 0.608696
    if transition_freq < decision_transition:
        decide.transition_freq += 1
        score += 1


    if score >= minimum_score:
        return True
    return False

    
def main():
    acc = {}
    dga_total = real_total = 0 
    guessed_total = correct_total = 0

    decide.entropy = decide.length = decide.bigram_freq = decide.trigram_freq = decide.vowel_freq = decide.consec_consonant_freq = decide.transition_freq = 0

    # real_consec = dga_consec = 0
    # real_vowels = dga_vowels = 0
    # real_transitions = dga_transitions = 0
    # real_tg = real_bg = dga_tg = dga_bg = 0

    with open("./data/test_domains.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = DictReader(file)

        for row in reader:
            status = row["status"]
            fqdn = row["domain"]
            domain = fqdn[:fqdn.rfind('.')]
            
            entropy = shannon_entropy(domain)
            length = len(domain)
            (bigram_freq, trigram_freq) = n_gram_freqs(domain)
            vowel_freq = vowels_freq(domain)
            consec_consonant_freq = consec_consonants_freq(domain)
            transition_freq = transitions_freq(domain)

            if decide(entropy, length, bigram_freq, trigram_freq, vowel_freq, consec_consonant_freq, transition_freq):
                guessed_total += 1
                if status == "dga":
                    correct_total += 1
            # elif status == "dga":
            #     print(domain)

            if status == "dga": 
                dga_total += 1
                # dga_consec += consec_consonants
                # dga_vowels += vowel_freq
                # dga_transitions += transition_freq
                # dga_bg += bigram_freq
                # dga_tg += trigram_freq
            else:
                real_total += 1
                # real_consec += consec_consonants
                # real_vowels += vowel_freq
                # real_transitions += transition_freq
                # real_bg += bigram_freq
                # real_tg += trigram_freq

    try:
        acc["precision"] = correct_total/guessed_total
        acc["miss_rate"] = 1 - correct_total/dga_total
        acc["false_pos"] = (guessed_total - correct_total)/real_total
    except ZeroDivisionError:
        acc["precision"] = 0.0
        acc["miss_rate"] = 0.0
        acc["false_pos"] = 0.0

    print(f"Classification Accuracy: {acc["precision"]}")
    print(f"Missed %: {acc["miss_rate"]}")
    print(f"False Positive %: {acc['false_pos']}")

    # print(f"Entropy decisions: {decide.entropy}")
    # print(f"Length decisions: {decide.length}")
    # print(f"Bigram decisions: {decide.bigram_freq}") 
    # print(f"Trigram decisions: {decide.trigram_freq}") 
    # print(f"Vowel decisions: {decide.vowel_freq}")
    # print(f"Consonant decisions: {decide.consec_consonant_freq}")
    # print(f"Transition decisions: {decide.transition_freq}")

    # print(f"Avg real consec consonants freq: {real_consec / real_total}")
    # print(f"Avg dga consec consonants freq: {dga_consec / dga_total}")

    # print(f"Avg real vowel freq: {real_vowels / real_total}")
    # print(f"Avg dga vowel freq: {dga_vowels / dga_total}")

    # print(f"Avg real transition freq: {real_transitions / real_total}")
    # print(f"Avg dga transition freq: {dga_transitions / dga_total}")

    # print(f"Avg real bg freq: {real_bg / real_total}")
    # print(f"Avg real tg freq: {real_tg / real_total}")
    # print(f"Avg dga bg freq: {dga_bg / real_total}")
    # print(f"Avg dga tg freq: {dga_tg / real_total}")


if __name__ == "__main__":
    main()