dna = "ATGCGCGATTACAGGCTTAGCGCATGA"
dna = dna.upper()
length = len(dna)

a_count = dna.count("A")
t_count = dna.count("T")
g_count = dna.count("G")
c_count = dna.count("C")

print("Base counts:")
print("  A:", a_count)
print("  T:", t_count)
print("  G:", g_count)
print("  C:", c_count)

print("Sequence:", dna)
print("Length:", length, "bases")

gc_content = (g_count + c_count) / length * 100
print("GC content:", round(gc_content, 1), "%")

at_content = (a_count + t_count) / length * 100
print("AT content:", round(at_content, 1), "%")
