# Imports
import sys # We need sys to read CLI arguments

# Function definitions
def validate_sequence(sequence, k):
    '''
    Validate the input DNA sequence by ensuring it is long enough to contain k-mers and doesn't contain any invalid characters.
    Args:
        sequence (str): The DNA sequence to be validated.
        k (int): The length of the k-mer to be validated against.
    Returns:
        bool: True if the sequence is valid (long enough and contains no invalid characters), False otherwise
    '''
    if len(sequence) < k: # The sequence must be at least as long as k to contain any k-mers
        return False
    for nucleotide in sequence: # For each character in the sequenec, check if it is a digit. 
        if nucleotide in '1234567890':
            return False # If any character is a digit, the sequence is invalid.
    # This edit is in response to test case: "FAILED test_kmer_analyzer.py::test_validate_sequence[ACGTN-2-False] - AssertionError: assert True == False"
    for nucleotide in sequence: # For each character in the sequence, check if it is a valid DNA character (A, C, G, T).
        if nucleotide not in 'ACGT':
            return False # If any character is not a valid DNA character, the sequence is invalid.
    return True # If the sequence is long enough and contains no invalid characters, it is valid.

def update_kmer_count(kmer_data, kmer, next_char):
    '''
    Update the k-mer count and next character frequency in the provided kmer_data dict for a given k-mer and its following character.
    If the k-mer is not already in the kmer_data, it initializes the count and next character frequency. If the k-mer already exists, it increments the count and updates the frequency of the next character accordingly.
    Args:
        kmer_data (dict): The existing k-mer data structure to be updated.
        kmer (str): The specific k-mer being updated.
        next_char (str): The character that follows the k-mer in the sequence.
    Returns:
        dict: The updated kmer_data dictionary with the new counts and next character frequencies.
    '''
    if kmer not in kmer_data: # If the k-mer is not already in the kmer_data, initialize its count and next character frequency.
        kmer_data[kmer] = {'count': 0, 'next_chars': {}}
    
    kmer_data[kmer]['count'] += 1 # Increment the k-mer count by 1 for each occurrence of the k-mer in the sequence.
    
    if next_char not in kmer_data[kmer]['next_chars']: # If the next character is not already in the next_chars dict for this k-mer, initialize its frequency.
        kmer_data[kmer]['next_chars'][next_char] = 0 # Initialize the frequency of the next character to 0 if it is not already present in the next_chars dict for this k-mer.
    kmer_data[kmer]['next_chars'][next_char] += 1 # Increment the frequency of the next character by 1 for each occurrence of this next character following the k-mer in the sequence.

    return kmer_data # Return the updated kmer_data dict with the new counts and next character frequencies.

def count_kmers_with_context(sequence, k):
    '''
    Count k-mers in the given DNA sequence and track the frequency of the next character that follows each k-mer in the sequence.
    The function iterates through the sequence and extracts each k-mer along with the next character, updating the counts and frequencies in a dict.
    Args:
        sequence (str): The DNA sequence to be analyzed for k-mer counts.
        k (int): The length of the k-mers to be counted.
        Returns:
            dict: A dictionary containing the counts and next character frequencies for each k-mer, structured as {kmer: {'count': int, 'next_chars': {char: freq}}}.
    '''
    kmer_data = {} # Initialize an empty dict to hold the k-mer counts and next character frequencies.
    
    for i in range(len(sequence) - k): # Iterate through the DNA sequence, stopping at the point where a full k-mer can no longer be extracted.
        kmer = sequence[i:i+k] # Extract the k-mer starting at index i and of length k.
        # This edit is in response to test case: FAILED test_kmer_analyzer.py::test_count_kmers_with_context[ACGT123-2-expected4] and so on.
        if not validate_sequence(kmer, k): # Validate the extracted k-mer using the validate_sequence function to ensure it is valid before counting it.
            continue # If the k-mer is invalid, skip it and continue to the next iteration of the loop.

        next_char = sequence[i+k] # Extract the next character that follows the k-mer, which is located at index i+k.
        # This edit is in response to test case: FAILED test_kmer_analyzer.py::test_count_kmers_with_context[ACGT123-2-expected4] and so on.
        if next_char in '1234567890': # If the next character is a digit, skip it and continue to the next iteration of the loop.
            continue
        
        kmer_data = update_kmer_count(kmer_data, kmer, next_char) # Upate the k-mer count and next character frequency in the kmer_data dict using the update_kmer_count function.
    
    return kmer_data # Return the final kmer_data dict containing the counts and next character frequencies for each k-mer in the sequence.


def write_results_to_file(kmer_data, output_filename):
    '''
    Write the k-mer counts and their next-character frequencies to a given output file, sorted alphabetically by k-mer.
    Args:
        kmer_data (dict): A dictionary containing k-mer counts and next-character
                          frequencies, structured as {kmer: {'count': int, 'next_chars': {char: freq}}}.
        output_filename (str): The name of the file to which the results will be written.
    Returns:
        None
    '''
    sorted_kmers = sorted(kmer_data.keys()) # Sort the k-mers alphabetically.
    
    with open(output_filename, 'w') as f: # Open the output file and write the sorted k-mers along with their next character frequencies.
        for kmer in sorted_kmers: # Foe each k-mer in the sorted list of k-mers, write the k-mer and its next character frequencies to the file.
            next_chars = kmer_data[kmer]['next_chars'] # Set next_chars to the next character frequencies for the current k-mer from the kmer_data dict.
            
            next_char_str = " ".join( # Create a string representation of the next character frequencies by joining each character and its frequency in the format "char:freq".
                f"{char}:{freq}" 
                for char, freq in sorted(next_chars.items())
            )
            
            f.write(f"{kmer} {next_char_str}\n") # Write the k-mer and its next character frequencies to the output file in the format "kmer char1:freq1 char2:freq2 ...".


def main():
    '''
    Main function to read DNA sequences from a file, validate them, count the k-mers and their next character frequencies, and write the results to an output file.
    The function expects three arguments via CLI: 
        i. The input sequence file 
        ii. The length of the k-mers to be analyzed, and 
        iii. The output file name.
    '''
    sequence_file = sys.argv[1] # The first CLI arg is the name of the input file containing DNA sequences.
    k = int(sys.argv[2]) # The second CLI arg is the length of the k-mers to be analyzed, which is cast to an integer.
    output_file = sys.argv[3] # The third CLI arg is the name of the output file where the results will be written.
    
    print(f"Reading sequences from {sequence_file}...") # Print read status to the console.

    with open(sequence_file, 'r') as f: # Open the input file
        for sequence in f: # Iterate through each line in the input file, treating each line as a separate DNA sequence to be analyzed.
            sequence = sequence.strip() # 'Strip' leading and trailing whitespace from the sequence.

            if not validate_sequence(sequence, k): # Validate the sequence using the validate_sequence function. 
                print(f"  Warning: Skipping sequence") # If the sequence is invalid, skip it and then print a warning message to the console.
                continue # If the sequence is valid, continue with the analysis.
            
            kmer_data = count_kmers_with_context(sequence, k) # Count the k-mers and their next character frequencies in the sequence using the count_kmers_with_context function, which returns a dict containing the counts and frequencies for each k-mer.
            
            write_results_to_file(kmer_data, output_file) # Write the k-mer counts and next character frequencies to the output file using the write_results_to_file function, which takes the kmer_data dict and the output file name as arguments.

if __name__ == '__main__':
    main()
