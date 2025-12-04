import sys
import re
from typing import Optional


class FileReader:
    @staticmethod
    def readFileIntoString(path: str) -> Optional[str]:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"Error: File not found at path: {path}")
            return None
        except Exception as e:
            print(f"An error occurred while reading the file: {e}")
            return None


class TextData:
    def __init__(self, file_path: str, text: str):
        self.fileName = file_path
        self.text = text
        self.numberOfVowels = 0
        self.numberOfConsonants = 0
        self.numberOfLetters = 0
        self.numberOfSentences = 0
        self.longestWord = ""
        self._analyze_text()

    def _analyze_text(self):
        normalized_text = re.sub(r'[^a-zA-Z]', '', self.text).lower()
        self.numberOfLetters = len(normalized_text)

        vowels = "aeiou"
        self.numberOfVowels = sum(normalized_text.count(v) for v in vowels)
        self.numberOfConsonants = self.numberOfLetters - self.numberOfVowels

        sentences = re.split(r'[.!?]+', self.text.strip())
        self.numberOfSentences = len([s for s in sentences if s.strip()])

        words = re.findall(r'\b[a-zA-Z]+\b', self.text)
        self.longestWord = max(words, key=len) if words else ""

    def getFilename(self) -> str: return self.fileName

    def getText(self) -> str: return self.text

    def getNumberOfVowels(self) -> int: return self.numberOfVowels

    def getNumberOfConsonants(self) -> int: return self.numberOfConsonants

    def getNumberOfLetters(self) -> int: return self.numberOfLetters

    def getNumberOfSentences(self) -> int: return self.numberOfSentences

    def getLongestWord(self) -> str: return self.longestWord

    def __str__(self):
        return (f"\nText Data Report for File: {self.getFilename()}\n"
                f"---------------------------------------------------\n"
                f"Total Letters (a-z, A-Z): {self.getNumberOfLetters()}\n"
                f"Vowels: {self.getNumberOfVowels()}\n"
                f"Consonants: {self.getNumberOfConsonants()}\n"
                f"Sentences: {self.getNumberOfSentences()}\n"
                f"Longest Word: '{self.getLongestWord()}' (Length: {len(self.getLongestWord())})\n"
                f"---------------------------------------------------")


def main(args: list[str]):
    print("## Running Task 2: Program arguments and Text parsing ##")
    if len(args) < 2:
        print("Error: Please provide the path to the .txt file as a command-line argument.")
        print("Usage: python text_analyzer.py <path_to_txt_file>")
        return

    file_path = args[1]
    text_content = FileReader.readFileIntoString(file_path)

    if text_content is not None:
        text_data = TextData(file_path, text_content)
        print(text_data)


if __name__ == "__main__":
    temp_file_path = "textlab31.txt"
    try:
        with open(temp_file_path, "x") as f:
            f.write(
                "Bună! Acesta este un test pentru lab 3.1 de la POO (object oriented programming). Programul calculează vocale, consoane si propozitiile cate sunt...")
        print(f"Created temporary file '{temp_file_path}'. Run the script again with this file path or your own.")
    except FileExistsError:
        pass

    if len(sys.argv) < 2 and temp_file_path not in sys.argv:
        main(["text_analyzer.py", temp_file_path])
    else:
        main(sys.argv)