def DNA_strand(dna):
    seq = {"A":"T","T":"A","C":"G","G":"C"}
    dna_com = ""
    for i in dna:
        dna_com = dna_com + seq[i]
    return dna_com