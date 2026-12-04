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

# Step 1,3: GC and AT content turned into functions

def calculate_gc(dna):
    g_count = dna.count("G")
    c_count = dna.count("C")
    gc = (g_count + c_count) / len(dna) * 100
    return round(gc, 1)

def calculate_at(dna):
    a_count = dna.count("A")
    t_count = dna.count("T")
    at = (a_count + t_count) / len(dna) * 100
    return round(at, 1)

print("GC content:", calculate_gc(dna), "%")
print("AT content:", calculate_at(dna), "%")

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

# Step 3: Transcription
def transcribe(dna):
    rna = dna.replace("T", "U")
    return rna

rna = transcribe(dna)
print("RNA:", rna)

