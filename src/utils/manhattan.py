from scipy.spatial.distance import cityblock

def distanta_manhattan_manual(x, y):
    """
    Calculează manual distanța Manhattan dintre doi vectori
    
    Args:
        x (list): Primul vector de numere
        y (list): Al doilea vector de numere
        
    Returns:
        float: Suma diferențelor absolute |Xi - Yi|
    """
   
    return sum(abs(a - b) for a, b in zip(x, y))

def distanta_manhattan_scipy(x, y):
    """
    Calculează distanța Manhattan folosind funcția cityblock din scipy.
    """
    return cityblock(x, y)