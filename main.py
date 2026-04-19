from fractions import Fraction

def kasr_qoshish(kasr1, kasr2):
    kasr1 = Fraction(kasr1)
    kasr2 = Fraction(kasr2)
    natija = kasr1 + kasr2
    return natija.limit_denominator()

kasr1 = "1/2"
kasr2 = "1/4"
print(kasr_qoshish(kasr1, kasr2))
