# Typing Speed Tester

import time

print("====================================")
print("      TYPING SPEED TESTER")
print("====================================")

sentence = "Python is a powerful programming language"

print("\nType the following sentence:")
print("------------------------------------")
print(sentence)
print("------------------------------------")

input("Press Enter when you are ready...")

start_time = time.time()

user_text = input("\nStart typing: ")

end_time = time.time()

time_taken = end_time - start_time

typed_words = len(user_text.split())

wpm = (typed_words / time_taken) * 60

correct_characters = 0

for i in range(min(len(sentence), len(user_text))):

    if sentence[i] == user_text[i]:
        correct_characters += 1

accuracy = (correct_characters / len(sentence)) * 100

print("\n====================================")
print("             RESULT")
print("====================================")

print("Time Taken:", round(time_taken,2), "seconds")
print("Words Typed:", typed_words)
print("Typing Speed:", round(wpm,2), "WPM")
print("Accuracy:", round(accuracy,2), "%")

if wpm > 50:
    print("Excellent Typing Speed!")
elif wpm > 30:
    print("Good Typing Speed!")
else:
    print("Practice More!")

print("====================================")
