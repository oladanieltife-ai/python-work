# def list_strings(string):
#    return sorted (set(string))
# strings=["boy","pen","table","phone","charger", "boy","table"]
#
# answer= list_strings(strings)
# print(answer)
#
#
# def non_negative_numbers(number):
#     new_numbers = []
#     for num in number:
#         if num >= 0:
#             new_numbers.append(num)
#     return sorted (new_numbers)
# numbers=[-5,-4,-3,-2,-1,0,5,7,17,89]
# result= non_negative_numbers(numbers)
# print(result)



def remove_vowels(string):
    vowels= "aeiouAEIOU"
    new_string = []
    for character in string:
        if character in vowels:
            continue
        else:
            new_string.append(character)
    return "".join(new_string)
    # return "".join([ char for char in string if char not in string])
#
result= remove_vowels("we love python")
print(result)


# def list_strings(string):
#     new_string = []
#     for i in string:
#         if i in new_string:
#             continue
#         else:
#             new_string.append(i)
#     return sorted(new_string)
#    # return sorted (set(string))
#
#
#
# strings=["boy","pen","table","phone","charger", "boy","table"]
#
# print(list_strings(strings))


# 1. Create an account
# 2. Credit
# 3. Debit
# 4. Get Balance
# 5. Invest : if i invest an amount, with 10% interest in a year, hw much will i get