class Body ():
    def __init__(self, mass, shc, temperature):
        self.mass = mass > 0
        self.shc = shc
        self.temp = temperature
        if mass <= 0 or shc <= 0 or temperature < 0:
            raise ValueError('Mass, SHC or temperature not physically possible')

    def add_heat(self, added_heat):
        delta_t = (added_heat)/(self.mass * self.shc)
        self.temp += delta_t
        return self.temp

if __name__ == '__main__':
    body1 = Body(mass=100, shc= 0.15, temperature= 200)
    print(body1.add_heat(20))
    print(body1.add_heat(-40))
