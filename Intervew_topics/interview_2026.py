# UST interview questions ( 9th sept 2026)

#They asked Mostly on the OOPS concepts and some coding questions. Here are the questions they asked:
#1. Asked mostly on inheritence and different type of inheritence 
#2. Asked on  basics of oops like what is class instance, object instance and stuff
#3 Asked on super class
# asked multiple level inheritence



## Eximitas Interview ( 9th sept 2026)

## Asked python question to find the longest consecutive substring  (s1 = abcd, s2 = aattabcdll. you have to return abcd)- leetcode 387

#Grey Orange interview (17th sept)

# Given a string s, return the index of the first non-repeating character. If none exists, return -1.

# Input: s (length 1 to 10^5, lowercase letters)

# Example: s = "leetcode" → 0 ; s = "aabb" → -1

# def non_repeatig(s):
#     str1 = list[s]
#     for i in list(s):
#         if i in str1:
#             continue
#         else:
#             str1.append(i)

#     res = -1
#     i = 0
#     for j in range(i, len(s)):
#         if s[j] != s[i]:
#             i+=1
#         if i ==j:
#             continue


#         else:

# Login funcatanality testcases

# Honeycase scenario
#     1. website is working fine
#     2. user is able to write his username correctly
#     3. user is able to put is password correctly 
#     4. after clicking enter with right username, password user is able to access application
#     5. User should always see an option of forget username or password
# edge case
#     1. Username should not be more than 20 characters
#     2. Password should contain mix of alphabets and numeric values
#     3. In cases of wrong username,password  application should return wrong username or password
#     4. In case of multiple attempts with right username but wrong password (5 attempts), user should get a timeout
#     5. If user clicks on forget username or password it  takes user to different website
#     6. No characters should be allowed in username(=,(), ?)
#     7. User should not be able to put password before username

# File Upload testcases

# Honeycase scenario
#     1. As soon as user clicks on the file upload, it takes user to the local device location of home/user/downloads
#     2. User picks a file in desired format (pdf, jpg, png)
#     3 file size is under desired size (1mb - 20 mb)
#     4. user clicks on upload file and the file is uploaded on the application
# edge case   
#     1. User should get errord out if the file is picked is of different format
#     2. user should get errord out if the file is not under expected size
#     3. User should not ab able to select multiple files

# what is the difference between differnt type of htttps codes (401,402,403)


## Yield in python



# ```Marvell interview 19th Oct```

# write 2 


############ asked about basic oops, create two classs and inherit one of it, also asked how the codeflow of whole thing would work

# class Myclass1:
#   def __init__(self, name,age):
#     self.name = name
#     self.age = age
#   def disp1(self):
#     print("this is disp1")
#   def info(self):
#     print(f"name is {self.name} and age is {self.age}")

# class Myclass2(Myclass1):
#   def __init__(self,name,age,job):
#     super().__init__(name,age)
#     self.job = job
#   @property
#   def disp2(self):
#     print("this is disp2")
#   def role(self):
#     print(f" role is {self.job}")

# obj = Myclass2("Akarsh", 26, "SWE")
# obj.disp2
# obj.role()



############ gave this whole ass docstriing and asked to give this output from it 

# {"interface1": {"ip": "",

#          "status": ""},

# "interface2": {"ip": "",

#          "status": ""}

# "interface3": {"ip": "",

#          "status": ""}

# }

s='''ip - 192.168.151.77

name- interface1

status - up

ip - 192.168.151.78

name- interface2

status - down

ip - 192.168.151.76

name- interface3

status - up

ip - 192.168.151.70

name- interface4

status - down

ip - 192.168.151.75

name- interface5

status - up'''

# {"interface1": {"ip": "",

#          "status": ""},

# "interface2": {"ip": "",

#          "status": ""}

# "interface3": {"ip": "",

#          "status": ""}

 

# }

# import re

# s1 = s.join()
# print(s1)

# def seggregate_ips(s):
#   res = {}
#   s = s.join()
#   t
  

#   for i in s:
#     if i == 


####### Gave this question and asked me to return the dictionalry with sorted list

r = {"a":[65,30,10,5],
     "b":[15,2,20,40]}

res = {}

# def sort_dict(s):

#   for key,values in s.items():
#     temp = []
#     l,r = 0,1
#     while r < len(values) -1:
#       for i in range(r,len(values)):

s1 = [65,30,10,5]
l,r = 0,1
while l<len(s1)-1:
  for i in range(l,len(s1)):
    if s1[r]<s1[l]:
      s1[i] == s1[i+1]
      r+=1
  l+=1
print(s1)
  
  
        
################ on networking he asked basic questoins 

# 1: what is tcp/ip model and osi model
# 2: what happens when the data transfer starts from each layer, and wwhat protocls are being used there
# 3. how each layers are connected to each other and which and all 
# 4. what is arp
# 5. what is DHCP





#################### Happiest Mind Interview  #################

# print this output  
#nums = [101, 102, 103, 106, 107, 110, 111]

# #res = [ 104, 105, 108,109]


## Print this 
#nums = [101, 102, 103, 101, 104, 102, 105, 101]
# Output 
# {
#     101: [0, 3, 7],
#     102: [1, 5],
#     103: [2],
#     104: [4],
#     105: [6]
# }
  

# what are decorators
# what are constructorts?
# How do you handle exception in python?
# How do you open and edit a file in pyton
# how do you ssh to a ip using python
# what is the differnce between append and extend
# what is the difference bw git rebase and git merge