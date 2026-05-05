# DSP 439 Final Exam: Python
![GitHub Badge](https://img.shields.io/badge/test-badgeContent-orange?logo=github)

## Description
**The genome of an organism consists of a very long sequence of nucleic acids.** From a computational perspective, this can be thought of as a long string of letters where the alphabet consists only of A, C, G, and T (e.g. ATGTCTGTCTGAA). This string can be divided into overlapping substrings of length k. For example, if k = 2 then the substrings for the example sequence above are AT, TG, GT, TC, CT, TG, GT, TC, CT, TG, GA, and AA.
Genome assemblies are constructed from sequenced genome fragments by identifying each **substring (called a k-mer) and the substring that comes after it in the sequence.** Finding the order of all of the substrings in the fragments produces a whole genome. For example, if k = 2 then the substring TG in the example is either followed by GT or GA.

## Setup
Create and activate a **virtual environment** with [venv](https://docs.python.org/3/library/venv.html):
```py
# venv
python -m venv .my-env
source .my-env/bin/activate
```

Next, install ```requirements.txt``` to install dependencies:
```bash
# bash
pip install -r requirements.txt
```

## Usage
In terminal:
```bash
# bash
python Scripts/kmer_analyzer.py [input_file.txt] [k] [output_file.txt]
```

## AI Use Statement
I utilized the default AI chat window that is available within Visual Studio Code for my submission. The model I used was Claude Haiku 4.5.
A brief summary of my queries were essentially to understand the nature of errors, help with verifying code structure, and generating sample data.

You can find the detailed excerpts from my AI queries [here](Outputs/AI_logs.txt)