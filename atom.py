
class Atom:
    def __init__(self):
        self.protons = 1
        self.neutrons = 1
        self.electrons = 1

    def __init__(self, parm_protons, parm_neutrons, parm_electrons):
        self.protons = parm_protons
        self.neutrons = parm_neutrons
        self.electrons = parm_electrons

    def atomic_weight2(self):
        return self.protons + self.neutrons

