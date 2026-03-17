from typing import Generator, List
import math

def generate_variations(base_username: str) -> Generator[str, None, None]:
    """
    Generate all possible variations of a username by inserting dots.
    
    Args:
        base_username: The username string without any dots
        
    Yields:
        Each variation of the username with dots inserted
    """
    n = len(base_username)
    
    # If username is empty or single character, no dots can be inserted
    if n <= 1:
        yield base_username
        return
    
    # Total number of variations: 2^(n-1)
    total = 2 ** (n - 1)
    
    # Generate each variation using bitmask approach
    for mask in range(total):
        # Build the variation for this mask
        variation = []
        for i, char in enumerate(base_username):
            variation.append(char)
            # After each character except the last, check if we should insert a dot
            if i < n - 1:
                # Check the i-th bit of the mask (from least significant bit)
                # Bit 0 corresponds to position after first character
                if mask & (1 << i):
                    variation.append('.')
        
        yield ''.join(variation)

def get_variations_list(base_username: str) -> List[str]:
    """
    Generate all variations as a list (for smaller usernames).
    
    Args:
        base_username: The username string without any dots
        
    Returns:
        List of all variations
    """
    return list(generate_variations(base_username))

def count_variations(base_username: str) -> int:
    """
    Calculate the number of variations for a given base username.
    
    Args:
        base_username: The username string without any dots
        
    Returns:
        Number of possible variations
    """
    n = len(base_username)
    if n <= 1:
        return 1
    return 2 ** (n - 1)