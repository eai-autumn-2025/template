"""
Модуль vigenere.py - Реализация шифра Виженера

Функции:
    def delete_digit(keyword: str) -> str:
        Преобразовывает ключевое слово, удаляя из него символы не являющиеся буквами английского алфавит

    def encrypt(keyword: str) -> str:
        Шифрует текст сдвигом на количество позиций, заданное ключевым словом

    def decrypt(keyword: str) -> str:
        Расшифровывает текст, зашифрованный шифром Виженера
"""

from string import ascii_lowercase

num_of_a = 97
start_symbol_num = 32
number_of_symbols = 95

def delete_digit(keyword: str):
    keyword = keyword.lower()
    res = ""
    for symbol in keyword:
        if symbol in ascii_lowercase:
            res += symbol
        else:
            continue
    return res

def encrypt(plaintext: str, keyword: str):
    keyword = delete_digit(keyword)
    res = ""
    i = 0
    for symbol in plaintext:
        shift = ord(keyword[i]) - num_of_a
        new_symbol = chr(((ord(symbol) + shift - start_symbol_num) % number_of_symbols) + start_symbol_num)
        i = (i + 1) % len(keyword)
        res += new_symbol
    return res

def decrypt(ciphertext: str, keyword: str):
    keyword = delete_digit(keyword)
    res = ""
    i = 0
    for symbol in ciphertext:
        shift = ord(keyword[i]) - num_of_a
        new_symbol = chr(((ord(symbol) - shift - start_symbol_num) % number_of_symbols) + start_symbol_num)
        i = (i + 1) % len(keyword)
        res += new_symbol
    return res
print(encrypt("attack at dawn", "LEMON"))