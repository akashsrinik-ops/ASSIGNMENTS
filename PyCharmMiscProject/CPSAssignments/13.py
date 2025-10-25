#count the number of upper case and lower case letters

text=input("Enter the text:")
upper_case_count=0
lower_case_count=0

for i in text:
    if(ord(i)>=65 and ord(i)<=90):
        upper_case_count=upper_case_count+1

    elif(ord(i)>=97 and ord(i)<=122):
        lower_case_count=lower_case_count+1

print("Number of upper case letters:",upper_case_count)
print("Number of lower case letters:",lower_case_count)