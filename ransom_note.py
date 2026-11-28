
def can_construct(ransomNote: str, magazine: str) -> bool:
    """
    Determines if ransomNote can be constructed using letters from magazine.
    Each letter in magazine can only be used once.

    Parameters:
        ransomNote (str): The target string to construct.
        magazine (str): The source string with available characters.

    Returns:
        bool: True if ransomNote can be constructed, False otherwise.
    """
    letter_counts = {}

    # Count every available character in the magazine.
    for char in magazine:
        letter_counts[char] = letter_counts.get(char, 0) + 1

    # Check and consume each required character.
    for char in ransomNote:
        # Stop immediately if a character is missing or depleted.
        if letter_counts.get(char, 0) == 0:
            return False

        letter_counts[char] -= 1

    # All required characters were available.
    return True
