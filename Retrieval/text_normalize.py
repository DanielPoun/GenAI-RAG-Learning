import re
import string
import emoji
import contractions
import nltk

# from textblob import TextBlob
from nltk.stem import PorterStemmer, WordNetLemmatizer


class TextCleaning:
    def __init__(self, text):
        self.text = text

    def lowercase(self):
        self.text = self.text.lower()

    def remove_spaces(self):
        self.text = re.sub(r"\s+", " ", self.text).strip()

    def remove_special(self):
        self.text = re.sub(r"[^a-zA-Z0-9\s.]", "", self.text)

    def remove_url(self):
        self.text = re.sub(r"https?://\S+|www\.\S+", "", self.text)

    def remove_html(self):
        self.text = re.sub(r"<[^>]+>", "", self.text)

    def remove_duplicates(self):
        sentences = re.split(r"(?<=[.!?])\s+", self.text.strip())
        res = []

        for i in sentences:
            i = i.strip()

            if i and i not in res:
                res.append(i)

        self.text = " ".join(res)

    def remove_emoji(self):
        self.text = emoji.replace_emoji(self.text, "")

    def expand_contractions(self):
        self.text = contractions.fix(self.text)

    # def spelling_correction(self):
    #     self.text = str(TextBlob(self.text).correct())

    def remove_punctuation(self):
        punc = string.punctuation
        self.text = re.sub(f"[{re.escape(punc)}]", "", self.text)

    def basic_cleaning(self):
        for i in range(1, 11):
            if i in self.operations():
                self.confirm_operation(i)

    def stemming(self):
        stemmer = PorterStemmer()
        res = []

        for i in self.text.split():
            res.append(stemmer.stem(i))

        self.text = " ".join(res)

    def lemmatization(self):
        nltk.download("wordnet", quiet=True)

        lemmatizer = WordNetLemmatizer()
        res = []

        for i in self.text.split():
            res.append(lemmatizer.lemmatize(i))

        self.text = " ".join(res)

    def full_cleaning(self):
        self.basic_cleaning()
        self.confirm_operation(12)
        self.confirm_operation(13)

    def operations(self):

        return {
            1: ("Lowercase", self.lowercase),
            2: ("Remove extra spaces", self.remove_spaces),
            3: ("Remove special characters", self.remove_special),
            4: ("Remove URLs", self.remove_url),
            5: ("Remove HTML tags", self.remove_html),
            6: ("Remove duplicate sentences", self.remove_duplicates),
            7: ("Remove emojis", self.remove_emoji),
            8: ("Expand contractions", self.expand_contractions),
            # 9: ("Spelling correction", self.spelling_correction),
            10: ("Remove punctuation", self.remove_punctuation),
            11: ("Perform first 10 operations", self.basic_cleaning),
            12: ("Stemming", self.stemming),
            13: ("Lemmatization", self.lemmatization),
            14: ("Perform all operations", self.full_cleaning),
        }

    def confirm_operation(self, choice):

        name, method = self.operations()[choice]

        while True:
            ans = input(f"{name}? (y/n): ").strip().lower()

            if ans == "y":
                method()
                break

            elif ans == "n":
                break

            else:
                print("Enter y or n")

    def menu(self):

        operations = self.operations()

        while True:
            print("\nText Cleaning Operations\n")

            for key, value in operations.items():
                print(key, "-", value[0])

            print("0 - Exit")

            choice = input("\nEnter your choice: ")

            if not choice.isdigit():
                print("Enter a valid number")
                continue

            choice = int(choice)

            if choice == 0:
                break

            elif choice in operations:
                operations[choice][1]()

            else:
                print("Invalid choice")

    def rag_cleaning(self):
        self.text = re.sub(r"[ \t]+", " ", self.text)
        self.text = re.sub(r"\n{3,}", "\n\n", self.text)
        self.text = self.text.strip()

        return self.text

    def final_response(self):
        return self.text


# obj = TextCleaning("Machine_Learning.pdf")

# obj.menu()

# text = obj.final_response()

# print("\nFinal Transformed Text:\n")
# # print(text)

# with open("Machine_Learning_cleaned.pdf", "w", encoding="utf-8") as file:
#     file.write(text)
