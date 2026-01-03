import math

def setengah_lingkaran(r):
    return 0.5 * math.pi * r ** 2

def seperempat_lingkaran(r):
    return 0.25 * math.pi * r ** 2

def elips(a, b):
    return math.pi * a * b

def cincin(R, r):
    return math.pi * (R ** 2 - r ** 2)

def segitiga_sama_sisi(s):
    return (math.sqrt(3) / 4) * s ** 2

def segitiga_siku(a, b):
    return 0.5 * a * b

def oktagon(s):
    return 2 * (1 + math.sqrt(2)) * s ** 2

def dekagon(s):
    return (5 / 2) * s ** 2 * math.tan(math.radians(54))

def jajar_genjang_sudut(a, b, sudut):
    return a * b * math.sin(math.radians(sudut))

def trapesium_sama_kaki(a, b, t):
    return 0.5 * (a + b) * t