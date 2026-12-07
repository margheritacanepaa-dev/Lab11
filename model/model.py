import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()

        stazioni = DAO.get_all_stazioni()   # recupero le stazioni, sono in un dizionario con chiave id_stazione
        tratte = DAO.get_tratte_fino_anno(year)    # recupero le tratte fino all'anno selezionato

        # Per ogni tratta, recupera le due stazioni collegate e creo nodi e arco che le collega
        for tratta in tratte:
            s1 = stazioni.get(tratta.id_stazione1)
            s2 = stazioni.get(tratta.id_stazione2)

            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)
                self.G.add_edge(s1, s2)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes)      # la fz estrae tutti i nodi, poi li trasformo in lista

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        if node not in self.G:   # se non ci sono nodi
            return 0
        return self.G.degree[node]        #indica quanti archi partono/arrivano a quel nodo (vicini)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # ".number_connected_components(grafo)" conta quante componenti connesse ha il grafo non orientato
        return nx.number_connected_components(self.G)


    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        # Uso i metodi di ricerca di networkx "bfs_tree" e quello ricorsivo
        a = self.get_reachable_bfs_tree(start)
        b= self.get_reachable_recursive(start)
        print(f"Con BFS Networkx: {len(a)} stazioni trovate")
        print(f"Con metodo ricorsivo: {len(b)} stazioni trovate")
        return a



   # Metodo 1: trova i raggiungibili con il metodo di Networkx, bsf_tree (costruzione dell'albero)
    def get_reachable_bfs_tree(self, start):
        if start not in self.G:  # controllo se la stazione di partenza non è nel grafo
            return []

        tree = nx.bfs_tree(self.G, source=start)  # creo l'albero dei nodi raggiungibili
        raggiungibili = []
        for nodo in tree.nodes:  # inserisco ogni nodo trovato nella lista di stazioni raggiungibili
            if nodo != start:
                raggiungibili.append(nodo)
        return raggiungibili


   # Metodo 2: trovo i raggiungibili con metodo ricorsivo
    def get_reachable_recursive(self, start):
        if start not in self.G:
            return []

        visitati = [start]     # inizializzo i visitati con solo quella di partenza
        self.visita_ricorsiva(start, visitati)

        # Una volta aggiornati i nodi visitati, creo la lista di quelli raggiungibili
        raggiungibili = []
        for nodo in visitati: # Esclude la stazione di partenza dal risultato finale
            if nodo != start:
                raggiungibili.append(nodo)
        return raggiungibili      # a fine ricorsione ritorno i nodi (stazioni) raggiungibili


  # Fz per la ricorsione, esplora i vicini del nodo "corrente" e aggiunge quelli non ancora visitati
    def visita_ricorsiva(self, corrente, visitati):
        if corrente not in self.G:
            return
        # Prende i vicini diretti non ancora visitati
        nuovi_vicini_corrente = []
        for vicino in self.G.neighbors(corrente):       # per ogni vicino tra i vicini del nodo corrente
            if vicino not in visitati:
                visitati.append(vicino)      # aggiorno la lista dei visitati
                nuovi_vicini_corrente.append(vicino)       # aggiungo ai nuovi vicini

        # Se non ci sono più nuovi vicini da esplorare, la ricorsione su questo ramo termina
        if len(nuovi_vicini_corrente) == 0:
            return

        # Se ci sono altri vicini trovati, ricorro su ciascun nuovo vicino trovato
        for vicino in nuovi_vicini_corrente:
            self.visita_ricorsiva(vicino, visitati)       # passo il corrente come nodo da cui partire

