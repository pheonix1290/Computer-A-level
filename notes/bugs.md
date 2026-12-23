## BUG 1:
- ran into a bug that caused my nested if..elif statements not to work 
- the bug had to do with attribute or string, where:
     if drop_cat_off.lower() == "yes" or "y":

 - the n was an empty string and becaused of that python run it to be true all the time  even when it false.
# Solution:
  1. use 'in' method and put response in a list:
     if drop_cat_off.lower() in ["no", "n"]:  

  2. use  'or' correctly:
    if drop_cat_off.lower() == "yes" or  drop_cat_off.lower() == "y":  

## Bug 2:
-   a bug occured when I was creating a ceasar cipher tool that shift by +3.Apparently when I was converting the ASCII code back to string once it was shifted, when I run at , it returned none

# Solution:
- I had to loop up the string functions (.join) and (.replace) , my reason was because I ran a nested loop to convert it back to string,then put in a list if message pasted was more than one word, maybe a snetence or a phrase, and obviouly we didn't wnat words to be jined togetehr with no space, but I realized tehre was 2 solution for that, I use join after encrypted messages our appended to the string, or I cretae an empty string and cancatinate each word into empty string and I cantinate a space after each word is created

<py>
encrypt = [[107, 104, 111, 115], [112, 98], [100, 120, 113, 119]]
final_sentence = ""              

for message in encrypt:
    for new in message:
        final_sentence += chr(new)  
    final_sentence += " "           


</py>

or 

<py>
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
</py>