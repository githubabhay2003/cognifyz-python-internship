import string

def word_frequency_counter(file_path):
    """
    Reads a text file, counts the occurrences of each word,
    and displays the results alphabetically.

    Args:
        file_path: The path to the text file.
    """
    try:
        # 2. Read the file content.
        with open(file_path, 'r') as file:
            text = file.read()

        # 3. Process the text.
        # Remove punctuation.
        text = text.translate(str.maketrans('', '', string.punctuation))
        # Convert to lowercase and split into words.
        words = text.lower().split()

        # 4. Count the words using a dictionary.
        word_counts = {}
        for word in words:
            word_counts[word] = word_counts.get(word, 0) + 1

        # 5. Display the results in alphabetical order.
        print(f"Word frequency analysis for '{file_path}':")
        # Sort the dictionary by keys (words).
        sorted_words = sorted(word_counts.keys())
        
        if not sorted_words:
            print("The file is empty or contains no words.")
            return
            
        for word in sorted_words:
            print(f"'{word}': {word_counts[word]}")

    except FileNotFoundError:
        print(f"Error: The file at '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


# --- Interactive Example ---
# 1. Create a dummy text file for demonstration.
file_name = "sample_text.txt"
file_content = """
This is a sample text file.
It contains sample text to demonstrate the word count task.
A good task is a fun task.
Have fun!
"""
with open(file_name, 'w') as f:
    f.write(file_content)

print(f"A sample file named '{file_name}' has been created for you to test the script.\n")

# Run the counter on the created file.
word_frequency_counter(file_name)