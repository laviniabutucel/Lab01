from utils.manhattan import distanta_manhattan_manual, distanta_manhattan_scipy

def citeste_date(nume_fisier):
    """Citește doi vectori dintr-un fișier text."""
    with open(nume_fisier, 'r') as f:
       
        v1 = [float(nr) for nr in f.readline().split()]
        v2 = [float(nr) for nr in f.readline().split()]
    return v1, v2

if __name__ == "__main__":
   
    try:
        # 1. Citire date
        vector_x, vector_y = citeste_date("input.txt")
        
        # 2. Calcul manual
        d_manual = distanta_manhattan_manual(vector_x, vector_y)
        
        # 3. Calcul cu scipy
        d_scipy = distanta_manhattan_scipy(vector_x, vector_y)
        
        # 4. Afișare rezultate
        print(f"Vector X: {vector_x}")
        print(f"Vector Y: {vector_y}")
        print("-" * 30)
        print(f"Distanța Manhattan (Manual): {d_manual}")
        print(f"Distanța Manhattan (SciPy):  {d_scipy}")
        
    except FileNotFoundError:
        print("Eroare: Fișierul 'input.txt' nu a fost găsit!")
    except Exception as e:
        print(f"Eroare: {e}")