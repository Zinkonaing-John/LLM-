# user_input_text = input("Enter your text: ")
# print("You entered: ", user_input_text)

# words = user_input_text.split()

# word_count=len(words)

# print("Number of words: ", word_count)

# text_withour_spaces = user_input_text.replace(" ", "")
# char_count=len(text_withour_spaces)

# print("Number of characters: ", char_count)



# word_frequencies = {}

# for word in words:
#     cleaned_word = word.lower()
#     cleaned_word = ''.join(char for char in cleaned_word if char.isalnum())

#     if cleaned_word:
#         if cleaned_word in word_frequencies:
#             word_frequencies[cleaned_word] += 1 
#         else:
#             word_frequencies[cleaned_word] = 1

# most_frequent_word = None
# max_frequency = 0

# for word, frequency in word_frequencies.items():
#     if frequency > max_frequency:
#         max_frequency = frequency
#         most_frequent_word = word 

# if most_frequent_word:
#     print(f"The most frequent word is '{most_frequent_word}' with a frequency of {max_frequency}.")
# else:
#     print("No frequent words found.")

print("****** Text Analyzer ******")

user_input_text = input("Enter your text: ")


if not user_input_text.strip():
    print("No text entered.")
else:
    print("You entered: ", user_input_text)

    words = user_input_text.split()
    word_count = len(words)
    print("Number of words: ", word_count)

    text_without_spaces = user_input_text.replace(" ", "")
    char_count = len(text_without_spaces)
    print("Number of characters: ", char_count)

    word_frequencies = {}
    for word in words:
        cleaned_word = word.lower()
        cleaned_word = ''.join(char for char in cleaned_word if char.isalnum())

        if cleaned_word:
            word_frequencies[cleaned_word] = word_frequencies.get(cleaned_word, 0) + 1
            most_frequent_word = None
            max_frequency = 0

            if word_frequencies:
                for word, frequency in word_frequencies.items():
                    if frequency > max_frequency:
                        max_frequency = frequency
                        most_frequent_word = word 

                
                print(f"The most frequent word is '{most_frequent_word}' with a frequency of {max_frequency}.")
            else:
                print("No frequent words found.")

    print("Thank you for using the Text Analyzer!")
