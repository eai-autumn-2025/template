"""
Модуль rsa.py - Реализация ассиметричного шифрование RSA

Функции:
    def is_prime(n: int) -> bool:
        Проверяет число на простоту

    def gcd(a: int, b: int) -> int:
        Считает наибольший общий делитель двух чисел

    def multiplication(e: int, phi: int) -> int
        Находит число обратное данному мо модулю

    def generate_keypair(p: int, q: int) -> tuple[tuple[int, int], tuple[int, int]]
        Создает открытый и закрытый ключи

    def encrypt(public_key: tuple[int, int], text: str) -> list[int]
        Зашифровывает текст c помощью открытого ключа

    def decrypt(private_key: tuple[int, int], cipher_list: list[iny]) -> str
        Расшифровывает текст с помощью закрытого ключа


"""
from random import randint

def is_prime(n: int):
    if n <= 1:
        return False
    for i in range(2, round(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def gcd(a: int, b: int):
    c = a % b
    if c == 0:
        return b
    return gcd(b, c % b)

def multiplicative_inverse(e: int, phi: int):
    for d in range(1, phi + 1):
        if e * d % phi == 1:
            return d

def generate_keypair(p: int, q: int):
    if q != p  and is_prime(q) and is_prime(p):
        n = p * q
        phi = (p - 1) * (q - 1)
        e = randint(1, phi)
        while gcd(e, phi) != 1:
            e = randint(1, phi)
        d = multiplicative_inverse(e, phi)
        return ((e, n), (d, n))

def encrypt(public_key: tuple[int, int], text: str):
    res = []
    for symbol in text:
        cipher_symbol = ((ord(symbol) ** public_key[0]) % public_key[1])
        res.append(cipher_symbol)
    return res

def decrypt(private_key: tuple[int, int], cipher_list: list[int]):
    res = []
    for symbol in cipher_list:
        cipher_symbol = ((symbol ** private_key[0]) % private_key[1])
        res.append(chr(cipher_symbol))
    return ''.join(res)
