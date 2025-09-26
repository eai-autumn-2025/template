"""
Модуль caesar.py - Реализация шифра Цезаря

Функции:
    def encrypt(plaintext: str, shift: int) -> str
        Шифрует текст сдвигом на заданное количество позиций.

    def decrypt(ciphertext: str, shift: int) -> str
        Расшифровывает текст, зашифрованный шифром Цезаря.
"""


start_symbol_num = 32
number_of_symbols = 95
"""
Модуль hack.py - Реализация автоматического взлома шифра Цезаря

Функции:
    def hack(ciphertext: str) -> tuple[str, int]\
        Расшифровывает текст, зашифрованный шифром Цезаря, перебирая ключи от 1 до 25 и затем проводя частотный анализ
"""
def encrypt(plaintext: str, shift: int):
    res = ''
    for symbol in plaintext:
        new_symbol = chr((ord(symbol) + shift - start_symbol_num) % number_of_symbols + start_symbol_num)
        res += new_symbol
    return res


def decrypt(ciphertext: str, shift: int):
    res = ''
    for symbol in ciphertext:
        prev_symbol = chr((ord(symbol) - shift - start_symbol_num) % number_of_symbols + start_symbol_num)
        res += prev_symbol
    return res
