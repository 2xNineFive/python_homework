# Write your code here.

# Q1
def hello():
    return "Hello!"

#Q2
def greet(name):
    return "Hello, " + name + "!"

# Q3
def calc(num1, num2, operation='multiply'):
    try:
        if operation == 'multiply':
            return num1 * num2
        
        elif operation == 'add':
            return num1 + num2
        
        elif operation == 'subtract':
            return num1 - num2
        
        elif operation == 'divide':
            return num1 / num2
        
        elif operation == 'modulo':
            return num1 % num2
        
        elif operation == 'int_divide':
            return num1 // num2
        
        elif operation == 'power':
            return num1 ** num2
        
    except ZeroDivisionError:
        return "You can't divide by 0!"
    
    except TypeError:
        return "You can't multiply those values!"
    

# Q4
def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "str":
            return str(value)
        elif data_type == "float":
            return float(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."
    
    
# Q5
def grade(*args):
    try: 
        average = sum(args)/len(args)
        match average:
            case average if average >= 90:
                return "A"
            case average if average >= 80:
                return "B"
            case average if average >= 70:
                return "C"
            case average if average >= 60:
                return "D"
            case average if average < 60:
                return "F"
    except TypeError:
        return "Invalid data was provided."
    
    # To study Lesson 1 with Claude, I downloaded a pdf of the material and uploaded it to the chat. Then Claude guided through all the material chunk by chunk. In one of those chunks I learned about case in Python and how it was similar to JS. I wanted to challenge myself to learn this programming technique as well. That is why you see this solution.  
    
    
# Q6
def repeat(string, count):
    result = ""
    for i in range(count):
        result = result + string
    return result
        
# Q7
def student_scores(request, **kwargs):
    if request == "mean":
        average = sum(kwargs.values())/len(kwargs.values())
        return average
    elif request == "best":
        best_score = 0
        best_name = ""
        for key, value in kwargs.items():
            # if kwargs.values() > best_score:
            #     best_score = kwargs.values()
            #     # I know this is not right technically because I do not know the language entirely, but that's my logic. 
            if value > best_score:
                best_score = value
                best_name = key
        return best_name
   
   
# Q8 
def titleize(string):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    working_list = string.split()
    answer_list = []
    for i, word in enumerate(working_list):
        if i == 0:
            answer_list.append(word.capitalize())
        elif i == len(working_list) - 1:
            answer_list.append(word.capitalize())
        elif word in little_words:
            answer_list.append(word)
        else: 
            answer_list.append(word.capitalize())
    return " ".join(answer_list)
            
# Q9
def hangman(secret, guess):
    answer = ""
    for letter in secret:
        if letter in guess:
            answer = answer + letter
        else:
            answer = answer + "_"
    return answer

# # Q10
# def pig_latin(string):
#     def pig_latin_word(string): 
#         vowels = ["a", "e", "i", "o", "u"]
#         answer = ""
#         add_vowel = "ay"
#         if string[0] in vowels:
#             answer = string + add_vowel
#             return answer
#         else:
#             counter = 0
#             # for letter in string:
#             #     if letter not in vowels:
#             #         counter += 1
#             #     # else:
#             #         # break
#             #     if letter in vowels:
#             #         break
            
#             for i, letter in enumerate(string):
#                 if letter == "q" and string[i + 1] == "u":
#                     counter += 2
#                 elif letter in vowels:
#                     break
#                 else: 
#                     counter += 1
#             answer = string[counter:] + string[:counter] + add_vowel
#             return answer
        
        
# Q10
def pig_latin(string):
    # pig_latin_word is a reusable function that allows me to work on a single word or several words in a sentence.
    def pig_latin_word(string): 
        vowels = ["a", "e", "i", "o", "u"]
        answer = ""
        add_vowel = "ay"
        if string[0] in vowels:
            answer = string + add_vowel
            return answer
        else:
            counter = 0
            for i, letter in enumerate(string):
                if letter == "q" and string[i + 1] == "u":
                    counter += 2
                elif letter in vowels:
                    break
                else: 
                    counter += 1
            answer = string[counter:] + string[:counter] + add_vowel
            return answer
    
    
    words = string.split()
    answer_list = []
    for word in words:
        answer_list.append(pig_latin_word(word))
    return " ".join(answer_list)
