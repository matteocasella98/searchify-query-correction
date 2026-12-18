def levenshtein_distance(string_1, string_2):

  """
   Funzione che calcola la distanza di edit tra due stringhe passate in ingresso
   Ritorna un numero che rappresenta il numero minimo di operazioni necessarie per trasformare la prima stringa nella seconda(rimozioni, aggiunte, sostituzioni di lettere)
  """

  m = len(string_1)
  n = len(string_2)

  #creiamo una matrice (m+1)x(n+1) con m lunghezza della prima parola ed n lunghezza della seconda parola, creiamo una lista di zeri lunga n+1
  matrix = [[0] * (n + 1) for _ in range(m + 1)]

  #inizializziamo la prima riga e la prima colonna
  for i in range(m + 1):
    matrix[i][0] = i
  for j in range(n + 1):
    matrix[0][j] = j

  # Calcoliamo i valori(costi) della matrice
  for i in range(1, m + 1):
    for j in range(1, n + 1):
      if string_1[i - 1] == string_2[j - 1]:
        cost = 0 #se le lettere delle due parole confrontate sono uguali, non vanno aggiunti costi ulteriori
      else:
        cost = 1 #se le lettere delle due parole confrontate sono diverse, in partenza va aggiunto 1 al costo
      matrix[i][j] = min(
        matrix[i - 1][j] + 1,         # costo per cancellazione lettera, si prende la cella sopra e si aggiunge 1
        matrix[i][j - 1] + 1,         # costo per inserimento lettera, si prende la cella a sinistra e si aggiunge 1
        matrix[i - 1][j - 1] + cost   # costo per sostituzione lettera o nessuna azione, si prende la cella in diagonale e si aggiunge il costo (0 se lettere uguali, 1 se lettere diverse)
      )
  return matrix[m][n]




def suggest_correction(query,dictionary, max_distance = 3):

  """
  Funzione che sfruttando la distanza di levenstein calcola quale è la correzione più probabile.
  Prende in input una query(ricerca in input) ed un dictionary(dizionario all'interno del quale cercare la correzione)
  Ritorna la frase composta dalle parole ritornate uguali se presenti nel dizionario o se cifre, oppure la parola corretta
  Max distance è un parametro aggiuntivo che determina un numero massimo di modifiche per correggere la parola, oltre la quale viene ritornata uguale
  """

  query = query.lower() #convertiamo la query in minuscolo per evitare problemi con maiuscole e minuscole
  words = query.split() #dividiamo per singola parola
  suggestions = [] #creiamo una lista vuota che sarà composta dalle parole suggerite

  for word in words:
    if word.isdigit() or len(word) <= 3 or word in dictionary:
      suggestions.append(word) #se la parola è nel dizionario o se è un numero o se più breve di tre lettere(articolo) lo ritorniamo uguale
      continue

  #inizializziamo il miglior suggerimento e la distanza minima ad un numero alto che verrà poi gradualmente abbassato
    best_suggestion = word
    min_distance = 100

  #cerchiamo ora il miglior suggerimento all'interno del dizionario
    for dict_word in dictionary:
      distance = levenshtein_distance(word,dict_word)
      if distance < min_distance:
        min_distance = distance
        best_suggestion = dict_word #la parola all'interno del dizionario con distanza minore diventerà il suggerimento

    if min_distance <= max_distance:
      suggestions.append(best_suggestion) #applichiamo la correzione
    else:
      suggestions.append(word) #non applichiamo la correzione, ma ritorniamo la parola originale

  return " ".join(suggestions) #ritorniamo la lista composta dalle parole corrette


searchify_dictionary = [
    "accesso", "amministrazione", "analisi", "anno", "annuale", "assunzione",
    "assistenza", "acquisti", "bilancio", "budget", "clienti", "comunicazioni",
    "contratto", "database", "dati",  "dipendenti", "documento", "e-mail",
    "fattura", "fatturato", "fatture", "ferie", "fornitore", "inventario",
    "licenziamenti", "logistica", "magazzino", "marketing", "obiettivi", "ordine",
    "pagamento", "password", "piano", "presentazione", "produzione", "progetto",
    "rapporto", "ricavi", "ricerca", "ricevuta", "risorse", "riunione",
    "server", "servizi", "settore", "sicurezza", "sistema", "spesa",
    "spese", "spedizione", "stipendi", "strategia", "supporto", "sviluppo",
    "tecnico", "ticket", "trimestre", "umane", "vendite", "verbale"
    ]


test_cases = [
    "vendite al dettaglio 2025",   #ok
    "strateggia di marketing",     #strateggia --> strategia(rimozione lettera)
    "faturato del trimedtre",      #faturato --> fatturato, trimedtre-->trimestre(aggiunta lettera)
    "email per il fornitore",      #email --> e-mail(aggiunta trattino)
    "sicureza sistema",            #sicureza --> sicurezza (aggiunta lettera)
    "inventario 2023",             #ok
    "amministrazzione database",   #amministrazzione-->amministrazione(rimozione lettera)
    "piana di sviluppo 2020",      #piana --> piano(scambio lettera)
    "ordn3 #2314",                 #ok
    "budget arruale",              #arruale --> annuale(scambio lettere)
    "spesa per risorse umane",     #ok (è presente spese nel dizionario ma anche spesa quindi viene ritornato uguale)
]


if __name__ == "__main__":
    ##TEST##
    
    print("*** Esempio funzionamento algoritmo Searchify ***") #intestazione
    for i,row in enumerate(test_cases,1):
      output = suggest_correction(row,searchify_dictionary)
      print(f"\nProva #{i}")
      print(f"Input: {row}")
      if row != output:
        print(f"  Forse cercavi: {output}")
      else:
        print(f"Output: {output}")
