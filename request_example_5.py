from enum import Enum

class AtomType(Enum):
    isotype = 1
    radioactive = 2
    ion = 3
    antimatter = 4
    stable = 5

class Atom:
    def __init__(self, name = " ", atomic_mass_unit = 0, neutrons_number = 0, protons_number = 0, electrons_number = 0):
        self.name = name
        self.atomic_mass_unit = atomic_mass_unit
        self.neutrons_number = neutrons_number
        self.protons_number = protons_number
        self.electrons_number = electrons_number

    def set_name(self, name):
        self.name = name

    def set_atomic_mass_unit(self, atomic_mass_unit):
        self.atomic_mass_unit = atomic_mass_unit

    def set_neutrons_number(self, neutrons_number):
        self.neutrons_number = neutrons_number
    
    def set_protons_number(self, protons_number):
        self.protons_number = protons_number
    
    def set_electrons_number(self, electrons_number):
        self.electrons_number = electrons_number

    def get_name(self):
        return self.name 

    def get_atomic_mass_unit(self):
        return self.atomic_mass_unit 

    def get_neutrons_number(self):
        return self.neutrons_number 
    
    def get_protons_number(self):
        return self.protons_number 
    
    def get_electrons_number(self):
        return self.electrons_number 
    
    def isNeutral(self):
        return self.neutrons_number == self.electrons_number
    
    def __str__(self):
        return f"Назва атому: {self.name}  Атомна маса: {self.atomic_mass_unit}  Кількість нейтронів: {self.neutrons_number}  Кількість Протонів:{self.protons_number}  Кількість електронів: {self.electrons_number}"
    
    def __del__(self):
        print(f"Атом {self.name} всьо")

def find_average_mass(atom_list):
    atomic_sum = 0
    mass_atoms = []

    for i in atom_list:
        mass_atoms.append(i.get_atomic_mass_unit())
        print(i)

    for i in mass_atoms:
        atomic_sum += i

    return atomic_sum

class Molecule:
    def __init__(self, name):
        self.name = name
        self.atoms = []

    def add_atom(self, atom):
        self.atoms.append(atom)

    def __str__(self):
        return f"Назва молекули: {self.name}  Список атомів: {self.atoms}"
    

def main():
    h = Atom("Гідроген", 1, 0, 1, 1)
    he = Atom("Гелій", 4, 2, 2, 2)
    c = Atom("Карбон", 12, 6, 6, 6)
    n = Atom("Нітроген", 14, 7, 7, 7)
    o = Atom("Оксиген", 16, 8, 8, 8)
    u = Atom("Уран", 238, 146, 92, 92)

    def create_molecule(molecule_name, atom_count, atom_type):
        i = 0
        while i < atom_count:
            molecule_name.add_atom(atom_type.get_name())
            i += 1

    water = Molecule("H2O")
    water.add_atom(h.get_name())
    water.add_atom(h.get_name())
    water.add_atom(o.get_name())

    methan = Molecule("CH4")
    methan.add_atom(c.get_name())
    create_molecule(methan, 4, h)

    saccharose = Molecule("C12H22O11")
    create_molecule(saccharose, 12, c)
    create_molecule(saccharose, 22, h)
    create_molecule(saccharose, 11, o)

    leu = Molecule("C6H13NO2")
    create_molecule(leu, 6, c)
    create_molecule(leu, 13, h)
    leu.add_atom(n.get_name())
    create_molecule(leu, 2, o)

    atoms = [h, he, c, n, o, u]
    molecumes = [water, methan, saccharose, leu]

    return atoms, molecumes

atoms, molecumes = main()

sum_of_atoms = find_average_mass(atoms)
print(f"сума атомних мас всіх атомів: {sum_of_atoms}")

for i in molecumes:
    print(i)