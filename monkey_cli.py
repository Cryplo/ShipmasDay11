import random
import time

def get_word_list():
    """Returns a list of common English words for the typing test."""
    return [
        "the", "be", "to", "of", "and", "a", "in", "that", "have", "I",
        "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
        "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
        "or", "an", "will", "my", "one", "all", "would", "there", "their", "what",
        "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
        "when", "make", "can", "like", "time", "no", "just", "him", "know", "take",
        "people", "into", "year", "your", "good", "some", "could", "them", "see", "other",
        "than", "then", "now", "look", "only", "come", "its", "over", "think", "also",
        "back", "after", "use", "two", "how", "our", "work", "first", "well", "way",
        "even", "new", "want", "because", "any", "these", "give", "day", "most", "us",
        "is", "was", "are", "been", "has", "had", "were", "said", "did", "having",
        "may", "should", "could", "might", "must", "can", "shall", "will", "would", "being",
        "here", "where", "why", "how", "when", "who", "what", "which", "whose", "whom",
        "such", "both", "each", "few", "more", "most", "other", "some", "through", "place",
        "during", "before", "after", "above", "below", "between", "under", "again", "further", "once"
    ]

def generate_test_words(word_list, count=25):
    """Randomly selects words from the word list."""
    return random.sample(word_list, count)

def calculate_wpm(time_seconds, word_count):
    """Calculates words per minute."""
    if time_seconds == 0:
        return 0
    return (word_count / time_seconds) * 60

def calculate_accuracy(original_words, typed_words):
    """Calculates accuracy as percentage of correctly typed words in correct positions."""
    if len(original_words) == 0:
        return 0

    correct_count = 0
    # Count words that match in the correct position
    for i in range(min(len(original_words), len(typed_words))):
        if original_words[i] == typed_words[i]:
            correct_count += 1

    return (correct_count / len(original_words)) * 100

def display_instructions():
    """Displays instructions for the typing test."""
    print("\n" + "="*60)
    print("MONKEY CLI")
    print("="*60)
    print(r"""
              __
         w  c(..)o   (
          \__(-)    __)
              /\   (
             /(_)___)
            w /|
             | \
            m  m
    """)
    print("\nInstructions:")
    print("- You will be shown 25 words on a single line")
    print("- Type them as quickly and accurately as possible")
    print("- Press Enter when you're done typing")
    print("\n" + "="*60 + "\n")

def main():
    """Main function to run the typing test."""
    # Display instructions
    display_instructions()

    # Wait for user to be ready
    input("Press Enter when you're ready to start...")
    print()

    # Generate test words
    word_list = get_word_list()
    test_words = generate_test_words(word_list, 25)
    test_string = " ".join(test_words)

    # Display the words to type
    print("Type these words:\n")
    print(test_string)
    print("\n" + "-"*60 + "\n")

    # Start timer and get user input
    start_time = time.time()
    user_input = input("Start typing: ")
    end_time = time.time()

    # Calculate time taken
    time_taken = end_time - start_time

    # Handle empty input
    if not user_input.strip():
        print("\nNo input detected. Please try again.")
        return

    # Parse user input into words
    typed_words = user_input.strip().split()

    # Calculate metrics
    raw_wpm = calculate_wpm(time_taken, len(typed_words))
    accuracy = calculate_accuracy(test_words, typed_words)
    actual_wpm = raw_wpm * (accuracy / 100)

    # Display results
    print("\n" + "="*60)
    print("RESULTS")
    print("="*60)
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {len(typed_words)}")
    print(f"Raw WPM: {raw_wpm:.2f}")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"Actual WPM: {actual_wpm:.2f}")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
