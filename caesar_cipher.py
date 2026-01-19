import optparse

# Takes in a plaintext message
# and an integer key and encrypts
# using the Caesar cipher approach
def encrypt(msg, key):
    # initialize a empty string
    result = ""

    # need to loop for each character in the string
    for char in msg:

        #checking to see if the characters is a letter
        if char.isalpha():

            # we are now determing our ASCII starting points
            start = ord('A') if char.isupper() else ord('a')

            # we need to convert our letters to numbers from 0-25
            # then we need to shift those numbers based on the key
            # and use %26 to wrap it around so we are not
            # looking for a imaginary 27th letter
            # we then need to convert it all back into ASCII text
            result += chr((ord(char) - start + key) % 26 + start)
        else:

            # just here to ensure if we get anything
            # thats not a letter that it stays unchanged
            result += char

    print(result)

# Takes in an encrypted message
# and an integer key and decrypts
# using the Caesar cipher approach
def decrypt(msg, key):
    result = ""

    # everything here is the same as above,
    # but for here we do need to inverse the math
    # since we are decrpyting
    for char in msg:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start - key) % 26 + start)
        else:
            result += char

    print(result)


def main():
    parser = optparse.OptionParser("usage%prog "+ "-f <decrypt | encrypt> -m <message> -k <key>")
    parser.add_option('-f', dest='function', type='string', help='[ decrypt | encrypt ]')
    parser.add_option('-m', dest='msg', type='string',  help='message to encrypt (plaintext) or decrypt (encrypted)')
    parser.add_option('-k', dest='key', type='int', help='cipher key as an integer')
    (options, args) = parser.parse_args()
    function = options.function
    if ((function != "encrypt" and function != "decrypt") or function == None):
        print('[-] You must specify a valid function: "encrypt" or "decrypt"')
        exit(0)
    msg = str(options.msg)
    key = int(options.key)
    if (msg == None) | (key == None):
        print('[-] You must specify a message and key.')
        exit(0)
    if function == "encrypt":
        encrypt(msg, key)
    elif function == "decrypt":
        decrypt(msg, key)

if __name__ == '__main__':
    main()

