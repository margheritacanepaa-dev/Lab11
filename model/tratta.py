from dataclasses import dataclass
from datetime import time

@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata: time
    anno: int

    def __str__(self):
        return f"Tratta {self.id}: {self.id_stazione1} <-> {self.id_stazione2} ({self.anno})"

    def __hash__(self):
        return hash(self.id)

    # Due istanze rappresentano la stessa tratta se hanno lo stesso id
    def __eq__(self, other):
        if not isinstance(other, Tratta):
            return False
        return self.id == other.id