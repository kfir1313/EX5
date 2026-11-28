class Body ():
    def __init__(self, mass, shc, temperature):
        self.mass = mass > 0
        self.shc = shc
        self.temp = temperature
        if mass <= 0 or shc <= 0 or temperature < 0:
            raise ValueError('Mass, SHC or temperature not physically possible')

