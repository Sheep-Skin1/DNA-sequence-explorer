# The DNA sequence
dna = "ATGCGCGATTACAGGCTTAGCGCATGA"
dna = dna.upper()

# Step 1: Length and base counts
length = len(dna)
print("Length:", length, "bases")

g_count = dna.count("G")
a_count = dna.count("A")
t_count = dna.count("T")
c_count = dna.count("C")

print("G:", g_count)
print("A:", a_count)
print("T:", t_count)
print("C:", c_count)

# Step 1: GC and AT content

gc_content = (g_count + c_count) / length * 100
print("GC content:", round(gc_content, 1), "%")

at_content = (a_count + t_count) / length * 100
print("AT content:", round(at_content, 1), "%")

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
