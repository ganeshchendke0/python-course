###Keyword parameter/Argument
#1. To neglect position parameter
#2. Assign value to para in function call
#3. para name in function call & function definition should be same
#4. From right to left (why:positional para)


def emp(id,name,sal,dept):
    data=f'ID: {id}\nNAME: {name}\nSALARY: {sal}\nDEPT: {dept}'
    return data

print(emp(101,"ABC",500000,"IT"))
print("##########")
print(emp(name="xyz",id=103,dept="admin",sal=40000))