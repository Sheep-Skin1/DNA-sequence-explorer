# The DNA sequence
dna = "ATGCGCGATTACAGGCTTAGCGCATGA"

# Step 2: Complement strand
complement = ""

for base in dna:
    if base == "A":
        complement = complement + "T"
        
    elif base == "T":
        complement = complement + "A"

    elif base == "G":
        complement = complement + "C"

    elif base == "C":
        complement = complement + "G"


print("Complement:", complement)

# Step 2: Reverse complement
reverse_complement = complement[::-1]
print("Reverse complement:", reverse_complement)
