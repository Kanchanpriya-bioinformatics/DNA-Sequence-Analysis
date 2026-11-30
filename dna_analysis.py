dna = "ATGCGATCGATCGATG"

print("DNA sequence:", dna)

print("Sequence Length:", len(dna))

print("A:", dna.count("A"))
print("T:", dna.count("T"))
print("G:", dna.count("G"))
print("c:", dna.count("C"))

gc = ((dna.count("G")+
       dna.count("C"))/ len(dna)) * 100

print("GC content:",gc, "%")

print("Nucleotide percentage:")

for base in "ATGC":
       percentage = (dna.count(base) / len(dna)) * 100
       print(base, ":", round(percentage, 2), "%")

