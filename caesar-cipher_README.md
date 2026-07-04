# Caesar Cipher

A Python implementation of the classical Caesar shift cipher — encrypts and
decrypts text by shifting each letter a fixed number of positions through the
alphabet.

## What it does

- Encrypts plaintext with a user-supplied shift key
- Decrypts ciphertext when the key is known
- Preserves non-alphabetic characters

## Why I built it

A foundational exercise from my Applied Cryptography coursework — implementing a
cipher by hand builds intuition for how substitution encryption works before
moving on to modern algorithms. Pairs with my
[caesar-cipher-cracker](https://github.com/ssan9876/caesar-cipher-cracker),
which breaks this cipher without the key.

## Usage

```bash
python caesar_cipher.py
```

## What I learned

Modular arithmetic behind substitution ciphers, character encoding, and why
simple substitution ciphers are trivially breakable — the motivation for
stronger cryptography.
