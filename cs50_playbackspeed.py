def playback(sen="This is the default example of for this py code."):
   sen = sen.replace(" ","...")
   print(sen)

sen = input("Enter your sentence: ")
# print(sen)

if sen:
    playback(sen)
else:
    playback()




