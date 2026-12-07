from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    # Recupera tutte le stazioni dal database nella tabella stazione, restituisce un dizionario con id_stazione: oggetto Stazione
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        stazioni = {}

        # Se la connessione non è disponibile, restituisce un dizionario vuoto
        if conn is None:
            return stazioni
        cursor = conn.cursor(dictionary=True)
        try:                                # !!! controllare se giusto il try qui
            query = """
                    SELECT id, nome, localita, altitudine, binari, attiva
                    FROM stazione
                """
            cursor.execute(query)

            for row in cursor:
                s = Stazione(**row)    # costruisco l'oggetto per ogni stazione
                stazioni[s.id] = s # associo al dizionario la stazione con quell'id
            return stazioni
        except Exception as e:
            print(f"Errore durante il recupero delle stazioni: {e}")
            return {}
        finally:
            cursor.close()
            conn.close()


    # Recupera le tratte dal database nella tabella tratta, con anno fino a quello indicato, così nel Model creiamo il grafo
    # solo con le tratte inaugurate fino all'anno scelto. Restituisce lista di oggetti tratta
    @staticmethod
    def get_tratte_fino_anno(max_anno):
        conn = DBConnect.get_connection()
        tratte = []

        if conn is None:
            return tratte
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                    SELECT id, id_stazione1, id_stazione2, distanza, tipo, durata, anno
                    FROM tratta
                    WHERE anno <= %s
                """
            cursor.execute(query, (max_anno,))     # eseguo con il parametro passato

            for row in cursor:
                t = Tratta(**row)
                tratte.append(t)
            return tratte
        except Exception as e:
            print(f"Errore durante il recupero delle tratte: {e}")
            return []
        finally:
            cursor.close()
            conn.close()


