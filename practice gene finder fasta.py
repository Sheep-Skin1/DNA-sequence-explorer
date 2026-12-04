def read_fasta(filename):
    sequence = ""
    with open(filename)as file:
        for line in file:
            line = line.strip()
            if not line.startswith(">"):
                sequence = sequence + line

        return sequence
    

dna = read_fasta("practice_gene.fasta.txt")

print("Length:", len(dna))
print("First 10 bases:", dna[:10])
