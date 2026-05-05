import sys

def validate_sequence(sequence, k):
    '''
    Validate the input DNA sequence by ensuring it is long enough to contain k-mers and doesn't contain any digits.
    Args:
        sequence (str): The DNA sequence to be validated.
        k (int): The length of the k-mer to be validated against.
    Returns:
        bool: True if the sequence is valid (long enough and contains no digits), False otherwise
    '''
    if len(sequence) < k:
        return False
    for nucleotide in sequence:
        if nucleotide in '1234567890':
            return False
    return True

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
    if kmer not in kmer_data:
        kmer_data[kmer] = {'count': 1, 'next_chars': {}}
    
    kmer_data[kmer]['count'] += 1
    
    if next_char not in kmer_data[kmer]['next_chars']:
        kmer_data[kmer]['next_chars'][next_char] = 0
    kmer_data[kmer]['next_chars'][next_char] += 1

    return kmer_data

def count_kmers_with_context(sequence, k):
    '''
    Count k-mers in the given DNA sequenec and track the ferquency of the next character that follows each k-mer in the sequence.
    The function iterates through the sequence and extracts each k-mer along with the next character, updating the counts and frequencies in a dict.
    Args:
        sequence (str): The DNA sequence to be analyzed for k-mer counts.
        k (int): The length of the k-mers to be counted.
        Returns:
            dict: A dictionary containing the counts and next character frequencies for each k-mer, structured as {kmer: {'count': int, 'next_chars': {char: freq}}}.
    '''
    kmer_data = {}
    
    for i in range(len(sequence) - k):
        kmer = sequence[i:i+k]
        next_char = sequence[i+k]
        
        kmer_data = update_kmer_count(kmer_data, kmer, next_char)
    
    return kmer_data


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
    sorted_kmers = sorted(kmer_data.keys())
    
    with open(output_filename, 'w') as f:
        for kmer in sorted_kmers:
            next_chars = kmer_data[kmer]['next_chars']
            
            next_char_str = " ".join(
                f"{char}:{freq}" 
                for char, freq in sorted(next_chars.items())
            )
            
            f.write(f"{kmer} {next_char_str}\n")


def main():
    '''
    Main function to read DNA sequences from a file, validate them, count the k-mers and their next character frequencies, and write the results to an output file.
    The function expects three arguments via CLI: 
        i. The input sequence file 
        ii. The length of the k-mers to be analyzed, and 
        iii. The output file name.
    '''
    sequence_file = sys.argv[1]
    k = int(sys.argv[2])
    output_file = sys.argv[3]
    
    print(f"Reading sequences from {sequence_file}...")

    with open(sequence_file, 'r') as f:
        for sequence in f:
            sequence = sequence.strip()

            if not validate_sequence(sequence, k):
                print(f"  Warning: Skipping sequence")
                continue
            
            kmer_data = count_kmers_with_context(sequence, k) 
            
            write_results_to_file(kmer_data, output_file)

if __name__ == '__main__':
    main()
