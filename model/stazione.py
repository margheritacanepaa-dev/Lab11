from dataclasses import dataclass

@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: int  # Flag di attività (es. 1 attiva, 0 non attiva)

   # Per stampare in output formattato come la traccia
    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    # Per usare l'oggetto come nodo del grafo
    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        # Due istanze rappresentano la stessa stazione se hanno lo stesso id
        if not isinstance(other, Stazione):
            return False
        return self.id == other.id

