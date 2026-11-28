dna = "ATGCGATCGATCGATC"

Print("DNA sequence:", dna)

Print("sequence Length:", len(dna))

Print("A:", dna. count("A"))
Print("T:", dna. count("T"))
Print("G:", dna. count("G"))

gc = ((dna.count("G") +
dna.count("C")) /len(dna)) + 100

print("GC content:", gc, "%")
