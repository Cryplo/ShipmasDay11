import random
import time
import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

app = typer.Typer()
console = Console()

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
    monkey_art = r"""
              __
         w  c(..)o   (
          \__(-)    __)
              /\   (
             /(_)___)
            w /|
             | \
            m  m
    """

    console.print()
    console.print(Panel.fit(
        "[bold yellow]MONKEY CLI[/bold yellow]\n" + monkey_art,
        border_style="yellow"
    ))

    instructions = Text()
    instructions.append("\nInstructions:\n", style="bold cyan")
    instructions.append("• You will be shown 25 words on a single line\n", style="white")
    instructions.append("• Type them as quickly and accurately as possible\n", style="white")
    instructions.append("• Press Enter when you're done typing\n", style="white")

    console.print(instructions)

@app.command()
def main():
    """Main function to run the typing test."""
    # Display instructions
    display_instructions()

    # Wait for user to be ready
    console.print()
    typer.prompt("Press Enter when you're ready to start", default="", show_default=False)
    console.print()

    # Generate test words
    word_list = get_word_list()
    test_words = generate_test_words(word_list, 25)
    test_string = " ".join(test_words)

    # Display the words to type
    console.print(Panel(test_string, title="[bold cyan]Type these words[/bold cyan]", border_style="cyan"))
    console.print()

    # Start timer and get user input
    start_time = time.time()
    user_input = typer.prompt("Start typing", default="", show_default=False)
    end_time = time.time()

    # Calculate time taken
    time_taken = end_time - start_time

    # Handle empty input
    if not user_input.strip():
        console.print("\n[bold red]No input detected. Please try again.[/bold red]\n")
        raise typer.Exit()

    # Parse user input into words
    typed_words = user_input.strip().split()

    # Calculate metrics
    raw_wpm = calculate_wpm(time_taken, len(typed_words))
    accuracy = calculate_accuracy(test_words, typed_words)
    actual_wpm = raw_wpm * (accuracy / 100)

    # Display results
    console.print()

    # Create results table
    table = Table(title="[bold yellow]RESULTS[/bold yellow]", show_header=False, border_style="yellow")
    table.add_column("Metric", style="cyan bold")
    table.add_column("Value", style="white")

    table.add_row("Time taken", f"{time_taken:.2f} seconds")
    table.add_row("Words typed", str(len(typed_words)))
    table.add_row("Raw WPM", f"{raw_wpm:.2f}")

    # Color code accuracy
    if accuracy >= 90:
        accuracy_style = "bold green"
    elif accuracy >= 70:
        accuracy_style = "bold yellow"
    else:
        accuracy_style = "bold red"
    table.add_row("Accuracy", f"[{accuracy_style}]{accuracy:.2f}%[/{accuracy_style}]")

    # Color code actual WPM
    if actual_wpm >= 60:
        wpm_style = "bold green"
    elif actual_wpm >= 40:
        wpm_style = "bold yellow"
    else:
        wpm_style = "bold white"
    table.add_row("Actual WPM", f"[{wpm_style}]{actual_wpm:.2f}[/{wpm_style}]")

    console.print(table)
    console.print()

if __name__ == "__main__":
    app()
