# Challenge 1
# Create a clean professional tagline from a messy user input.
# TUrn any jumbled slogan into a perfectly formatted, centre

# slogan = input("Enter your slogan: ")
# result = slogan.center(40)
# print(result.title())


# Challenge 2

# password = input("Enter your password: ")
# step = len(password)-2
# result1 = password[0:1]
# result2 = password[-1]
# main = result1 + (step*'*') + result2

# print('*'*30)
# print("Your masked password:",main)
# print('*'*30)

#Challenge 3
# name = input("Enter: ")
# result= name.replace('e','🐘')  .replace('a','✈️').replace('i','🍦').replace('o','🍅').replace('u','☂')
# print("Your scret code:",name)
# print("emoji code:",result)

# #Challenge 4
# url ="HTTPS://www.python.org/abc".lower()
# step1=url.replace('https://','').replace('http://','').replace('www.','')
# step2=step1.split('/')
# print(step2[0]) 

#challenge 5
# MY Photo (Final)#.JPEG
# image.Png
# hello () world
# #student#.txt

# clean = '''
# MY Photo (Final)#.JPEG
# image.Png
# hello () world
# #student#.txt
# '''.lower()
# step1= clean.replace('jpeg','jpg').replace('png','jpg').replace('#','').replace(' () ','_').replace('image','report')\
# .replace('my photo (final)','my_photo_final').strip( )

# for line in step1.splitlines():
#     print(line.center(50))




# line = "MY Photo (Final)#.JPEG".lower()
# line1="image.Png".lower()
# line2="hello () world".lower()
# line3="#student#.txt".lower()

# step1= line.replace('my photo (final)','my_photo_final').replace('#','').replace('jpeg','jpg')\
#       +line3.replace('#','')\
#       +line1.replace('png','jpg')\
#       +line2.replace(' () ','_')
