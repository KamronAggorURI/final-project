# This file is for testing results from kmer_analyzer.py. You can use pytest to run these tests.
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

# TODO: Add tests for the functions in kmer_analyzer.py. You can use the following categories of tests:
# 1. Correctness tests check whether the code calculates the quantity it is supposed to calculated. - COMPLETED
# 2. Parameter recovery tests check whether the implementation can recover correct parameters in well understood scenarios.
# 3. Convergence tests check whether iterative fitting procedures have actually reached a solution.
# 4. Identification tests check whether the solution is unique, and stable under small perturbations to the data.

# 1. Tests for Correctness
# This test conducts a correctness test for validate_sequence() in the following cases:
# - A valid sequence with a valid k value
# - A valid sequence with an invalid k value (k is out of bounds)
# - An invalid sequence containing non-nucleotide characters
# - An invalid sequence containing digits
# - An empty sequence

# Define a parameterized test for validate_sequence() to check its correctness across several scenarios.
@pytest.mark.parametrize("sequence, k, expected", [ # '@pytest.mark.parametrize' is a decorator that allows us to run the same test function with different sets of parameters. Here, we are testing the 'validate_sequence' function with various combinations of 'sequence' and 'k', and checking if the output matches the 'expected' result.
    ("ACGT", 2, True),  # Valid sequence with valid k
    ("ACGT", 5, False), # k is larger than sequence length
    ("ACGT123", 2, False), # Sequence contains digits
    ("ACGTN", 2, False), # Sequence contains invalid character
    ("", 1, False), # Empty sequence
])

# With the parameterization established, the test function 'test_validate_sequence' will be executed multiple times for each defined set of parameters:
def test_validate_sequence(sequence, k, expected):
    '''
    Test validate_sequence() with various parameters to make sure it correctly identifies valid and invalid sequences based on teh criteria defined in the function.
    Args:
        sequence (str): The DNA sequence to be validated.
        k (int): The length of the k-mer to be validated against.
        expected (bool): The expected result of the validation (True if valid, False if invalid).
    Returns:
        None
    '''
    from kmer_analyzer import validate_sequence
    assert validate_sequence(sequence, k) == expected

# Define a parameterized test for update_kmer_count() to check its correctness across several scenarios.
@pytest.mark.parametrize("kmer_data, kmer, next_char, expected", [ # Here, the 'kmer_data' is the existing dict that holds the counts and next characters for each k-mer, 'kmer' is the specific k-mer being updated, 'next_char' is the character that follows the k-mer in the sequence, and 'expected' is the expected result post-update.
    ({}, "AC", "G", {"AC": {"count": 1, "next_chars": {"G": 1}}}), # New k-mer added to empty data
    ({"AC": {"count": 1, "next_chars": {"G": 1}}}, "AC", "T", {"AC": {"count": 2, "next_chars": {"G": 1, "T": 1}}}), # Existing k-mer with new next_char
    ({"AC": {"count": 2, "next_chars": {"G": 1, "T": 1}}}, "AC", "G", {"AC": {"count": 3, "next_chars": {"G": 2, "T": 1}}}), # Existing k-mer with existing next_char
])

# With the parameterization established, the test function 'test_update_kmer_count' will be executed multiple times for each defined set of parameters:
def test_update_kmer_count(kmer_data, kmer, next_char, expected):
    '''
    Test update_kmer_count() with various parameters to ensure it correctly updates the k-mer counts and next character frequencies in the provided kmer_data dictionary.
    Args:
        kmer_data (dict): The existing k-mer data structure to be updated.
        kmer (str): The specific k-mer being updated.
        next_char (str): The character that follows the k-mer in the sequence.
        expected (dict): The expected state of the kmer_data after the update.
    Returns:
        None
    '''
    from kmer_analyzer import update_kmer_count
    assert update_kmer_count(kmer_data, kmer, next_char) == expected

# Define a parameterized test for count_kmers_with_context() to check its correctness across several scenarios.
@pytest.mark.parametrize("sequence, k, expected", [ # Here, 'sequence' is the input DNA sequence, 'k' is the length of the k-mers to be counted, and 'expected' is the expected output dictionary containing the counts and next character frequencies for each k-mer.
    ("ACGT", 2, {"AC": {"count": 1, "next_chars": {"G": 1}}, "CG": {"count": 1, "next_chars": {"T": 1}}}), # Valid sequence with valid k
    ("ACGT", 3, {"ACG": {"count": 1, "next_chars": {"T": 1}}}), # Valid sequence with k equal to sequence length minus one
    ("ACGT", 4, {}), # k equal to sequence length (no k-mers to count)
    ("ACGT", 5, {}), # k larger than sequence length (no k-mers to count)
    ("ACGT123", 2, {"AC": {"count": 1, "next_chars": {"G": 1}}, "CG": {"count": 1, "next_chars": {"T": 1}}}), # Sequence contains digits
    ("ACGT123", 3, {"ACG": {"count": 1, "next_chars": {"T": 1}}}), # Sequence contains digits with valid k
    ("ACGT123", 4, {}), # k equal to sequence length (no k-mers to count)
    ("ACGT123", 5, {}), # k larger than sequence length (no k-mers to count)
])

# With the parameterization established, the test function 'test_count_kmers_with_context' will be executed multiple times for each defined set of parameters:
def test_count_kmers_with_context(sequence, k, expected):
    '''
    Test count_kmers_with_context() with various parameters to ensure it correctly counts k-mers and their next character frequencies in the provided DNA sequence.
    Args:
        sequence (str): The DNA sequence to be analyzed for k-mer counts.
        k (int): The length of the k-mers to be counted.
        expected (dict): The expected output dictionary containing the counts and next character frequencies for each k-mer.
    Returns:
        None
    '''
    from kmer_analyzer import count_kmers_with_context
    assert count_kmers_with_context(sequence, k) == expected

# 2. Tests for Parameter Recovery
# This test checks whether the count_kmers_with_context() can recover the correct k-mer counts and next character frequencies from a known sequence.
# Define a test for parameter recovery in count_kmers_with_context() using a known sequence and expected k-mer counts:
def test_parameter_recovery():
    '''
    Test count_kmers_with_context() for parameter recovery by using a known DNA sequence and comparing the output to expected k-mer counts and next character frequencies.
    Args:
        None
    Returns:
        None
    '''
    from kmer_analyzer import count_kmers_with_context # Import count_kmers_with_context() from the kmer_analyzer module to perform the test
    sequence = "ACGTACGT" # Define a valid DNA sequence that contains repeating k-mers to test the parameter recovery of the function
    k = 2 # Set k to 2 to analyze 2-mers in the sequence
    expected = {
        "AC": {"count": 2, "next_chars": {"G":2}}, 
        "CG": {"count": 2, "next_chars": {"T": 2}}, 
        "GT": {"count": 1, "next_chars": {"A": 1}},
        "TA": {"count": 1, "next_chars": {"C": 1}}, # Expected output
    }
    assert count_kmers_with_context(sequence, k) == expected # Assert statement to check if the output matches the expectation

# 3. Tests for Convergence


# 4. Tests for Identification
# This test checks whether count_kmers_with_context() can uniquely identify k-mer counts and next character frequencies from a sequence
@pytest.mark.parametrize("sequence, k, expected", [ # Here, we're testing the function with different sequences and k values to see if it can uniquely identify the k-mer counts and...
    ("ACGT", 3, {"ACG": {"count": 1, "next_chars": {"T": 1}}}),
    ("ACGT123", 2, {
        "AC": {"count": 1, "next_chars": {"G": 1}},
        "CG": {"count": 1, "next_chars": {"T": 1}},
    }),
    ("ACGT123", 3, {
        "ACG": {"count": 1, "next_chars": {"T": 1}},
    }),
    ("ACGT123", 4, {}),
    ("ACGT123", 5, {}),
    ("ACGTACGT", 2, {
        "AC": {"count": 2, "next_chars": {"G": 2}},
        "CG": {"count": 2, "next_chars": {"T": 2}},
        "GT": {"count": 1, "next_chars": {"A": 1}},
        "TA": {"count": 1, "next_chars": {"C": 1}},
    }),
    ("AAAAAA", 2, {
        "AA": {"count": 4, "next_chars": {"A": 4}},
    }),
])

# With the parameterization estblished, the test function 'test_identification' will be executed multiple times for each defined set of parameters:
def test_identification(sequence, k, expected):
    '''
    Test count_kmers_with_context() for identification by using different DNA sequences and k values to check if the function can uniquely identify k-mer counts and next character frequencies.
    Args:
        sequence (str): The DNA sequence to be analyzed for k-mer counts.
        k (int): The length of the k-mers to be counted.
        expected (dict): The expected output dictionary containing the counts and next character frequencies for each k-mer.
    Returns:
        None
    '''
    from kmer_analyzer import count_kmers_with_context # Import count_kmers_with_context() from the kmer_analyzer module to perform the test
    assert count_kmers_with_context(sequence, k) == expected # Assert statement to check if the output matches the expectation

# Define main function to run the tests when this script is executed directly
if __name__ == "__main__":
    pytest.main()
