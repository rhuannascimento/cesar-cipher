import string
from collections import Counter

MESSAGE = "Network security"
KEY = 3


def caesar_cipher(text: str, shift: int) -> str:
    result = ""

    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        else:
            result += char

    return result


decrypt_caesar = lambda text, shift: caesar_cipher(text, -shift)


def letter_frequencies(text):
    text = text.lower()
    letters_only = [c for c in text if c in string.ascii_lowercase]
    total = len(letters_only)
    freq = Counter(letters_only)
    return {c: freq[c] / total if total > 0 else 0 for c in string.ascii_lowercase}


def chi_squared_distance(freq1, freq2):
    return sum(
        ((freq1[c] - freq2[c]) ** 2) / (freq2[c] + 1e-9) for c in string.ascii_lowercase
    )


def cryptanalysis(ciphertext, reference_text):
    ref_freq = letter_frequencies(reference_text)

    best_key = None
    best_score = float("inf")
    best_plaintext = ""

    for key in range(1, 26):
        decrypted = decrypt_caesar(ciphertext, key)
        freq = letter_frequencies(decrypted)
        score = chi_squared_distance(freq, ref_freq)

        if score < best_score:
            best_score = score
            best_key = key
            best_plaintext = decrypted

    return best_key, best_plaintext


if __name__ == "__main__":
    with open("reference.txt", "r", encoding="utf-8") as f:
        reference = f.read()

    ciphertext = caesar_cipher(MESSAGE, KEY)

    key, plaintext = cryptanalysis(ciphertext, reference)

    print("Chave encontrada:", key)
    print("Texto provável:", plaintext)
