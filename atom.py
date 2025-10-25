
class Atom:
    def __init__(self, parm_protons=1, parm_neutrons=1, parm_electrons=1):
        self.protons = parm_protons
        self.neutrons = parm_neutrons
        self.electrons = parm_electrons

    def atomic_weight2(self):
        return self.protons + self.neutrons

