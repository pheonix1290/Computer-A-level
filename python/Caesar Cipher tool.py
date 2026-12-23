#---------------------------------------------------------------------------------------
# Name:        caesar Cipher tool
# Purpose:
#
# Author:      annabel ene
#
# Created:     22/12/2026
# Copyright:   (c) annabel ene 2026
# Licence:     <your licence>
#---------------------------------------------------------------------------------------
# sperate function to shift ascii values by +3
def getCaesarCiphertool(code, isPresent):
    if isPresent :

        encryptMessage = []
        for num in code:
           message = []
           for number in num:
               number += 3
               message.append(number)
           encryptMessage.append(message)
        encrypt_message = getEncryptiontool(encryptMessage, isPresent)
        return encrypt_message
    else:
        encryptMessage = []
        for num in code:
            num += 3
            encryptMessage.append(num)

        isPresent = False
        encrypt_message = getEncryptiontool(encryptMessage, isPresent)
        return encrypt_message
# seperate function the shifted ascii code back to a string
def getEncryptiontool(encrypt, space):

    if space :
         messAge = []
         for text in encrypt:
            newMessage = ""
            for new in text:
               newText = chr(new)
               newMessage += newText
            messAge.append(newMessage)
         crypted = " ".join(messAge)
         return crypted
    else:
        encryptedText = ""
        for text in encrypt:
            newText = chr(text)
            encryptedText += newText
        return encryptedText
def main():
    usersInput = input("Type in any word, letter or phrase")

    spaceIsPresnet = " " in usersInput # checks if ther is space present

    if spaceIsPresnet:

        convert = usersInput.split()  # split the string into a list where they is a divider
        all_ascii_words= []

        for char in convert:
            new_ascci_word = []
            for word in char:
                new_code = ord(word)
                new_ascci_word.append(new_code)
            all_ascii_words.append(new_ascci_word)
        spaceIsPresent = True
        encryptCode = getCaesarCiphertool(all_ascii_words, spaceIsPresent)
        print(encryptCode)
    else:
        convert = list(usersInput)
        all_ascii_words = []
        for char in convert:
            new_code = ord(char)
            all_ascii_words.append(new_code)
        spaceIsPresent = False
        encryptCode = getCaesarCiphertool(all_ascii_words, spaceIsPresent)
        print(encryptCode)


if __name__ == '__main__':
    main()
