"""
Модуль hack.py - Реализация автоматического взлома шифра Цезаря

Функции:
    def hack(ciphertext: str) -> tuple[str, int]\
        Расшифровывает текст, зашифрованный шифром Цезаря, перебирая ключи от 1 до 25 и затем проводя частотный анализ
"""

from caesar import decrypt
from string import ascii_lowercase
from math import inf
def hack(ciphertext:str) -> tuple[str, int]:
    letters_frequency = {
        "a": 8.2,
        "b": 1.5,
        "c": 2.8,
        "d": 4.3,
        "e": 12.7,
        "f": 2.2,
        "g": 2.0,
        "h": 6.1,
        "i": 7.0,
        "j": 0.15,
        "k": 0.77,
        "l": 4.0,
        "m": 2.4,
        "n": 6.7,
        "o": 7.5,
        "p": 1.9,
        "q": 0.095,
        "r": 6.0,
        "s": 6.3,
        "t": 9.1,
        "u": 2.8,
        "v": 0.98,
        "w": 2.4,
        "x": 0.15,
        "y": 2.0,
        "z": 0.074

    }
    best_res = inf
    best_text = ""
    best_shift = 0

    for shift in range(1, 26):
        res = 0
        decrypted_text = decrypt(ciphertext, shift)
        for letter in ascii_lowercase:
            k = decrypted_text.count(letter)/len(decrypted_text) * 100
            res += abs(k - letters_frequency[letter])
        if res < best_res:
            best_res = res
            best_text = decrypted_text
            best_shift = shift
    return best_text, best_shift




