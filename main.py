
import random

class FeistelCipher:
    def __init__(self, rounds=8):
        self.rounds = rounds
        random.seed(100)
        self.keys = [format(random.randint(0,255), "08b") for _ in range(rounds)]

    def xor(self, a, b):
        return format(int(a,2)^int(b,2), f"0{len(a)}b")

    def f(self, right, key):
        return self.xor(right, key)

    def encrypt(self, block):
        L, R = block[:8], block[8:]
        print("\nEncryption Trace")
        print("-"*50)
        print(f"L0={L}  R0={R}")

        for i in range(self.rounds):
            newL = R
            newR = self.xor(L, self.f(R, self.keys[i]))
            L, R = newL, newR
            print(f"Round {i+1}: L={L}  R={R}")

        return L + R

def hamming(a,b):
    return sum(x!=y for x,y in zip(a,b))

def main():
    print("="*60)
    print(" FEISTEL CIPHER & AVALANCHE EFFECT VISUALIZER ")
    print("="*60)

    pt = input("Enter 16-bit plaintext: ").strip()

    if len(pt)!=16 or set(pt)-set("01"):
        print("Invalid input. Enter exactly 16 binary bits.")
        return

    cipher = FeistelCipher(rounds=8)

    print("\nRound Keys")
    for i,k in enumerate(cipher.keys,1):
        print(f"K{i}: {k}")

    c1 = cipher.encrypt(pt)

    flipped = ('1' if pt[0]=='0' else '0') + pt[1:]

    print("\nOriginal Plaintext :", pt)
    print("Modified Plaintext :", flipped)

    c2 = cipher.encrypt(flipped)

    diff = hamming(c1,c2)
    avalanche = diff/len(c1)*100

    print("\nRESULTS")
    print("-"*50)
    print("Ciphertext 1 :", c1)
    print("Ciphertext 2 :", c2)
    print("Changed Bits :", diff)
    print(f"Avalanche Effect : {avalanche:.2f}%")

if __name__ == "__main__":
    main()
