# Progetto del corso di Linguaggi di Programmazione — anno accademico 2026/2027

**Consegna del progetto:** venerdì 15 gennaio 2027.

**Orali:** venerdì 22 gennaio 2027 oppure venerdì 5 febbraio 2027.

## Panoramica del Progetto

In questo progetto è richiesto di progettare e implementare un Linguaggio Specifico di Dominio (Domain-Specific Language o DSL), focalizzato su un dominio applicativo a scelta. Il compito si basa sui concetti trattati nel corso. In particolare, il linguaggio deve avere:

- domini semantici chiari e ben definiti;
- binding dei nomi, con ambiente e store distinti;
- una regola di scoping chiara, presumibilmente statica; se diversa, motivata dal dominio applicativo;
- una gestione della memoria a stack;
- strutture di controllo e funzioni;
- un'interpretazione basata sull'albero sintattico astratto (AST).

Il progetto si presenta all'esame orale, con slide e una demo.

## Implementazione

### 1. Selezione di un Dominio Applicativo

La scelta del dominio applicativo è parte importante del progetto: da essa dipendono gli operatori del linguaggio, gli esempi e la presentazione dei risultati. Scegliere un dominio non banale, ad esempio uno dei seguenti. È possibile contattare il docente per consigli nel caso si intenda sviluppare un tema diverso:

- **Elaborazione di Immagini**: Creare un linguaggio per manipolare immagini, dove le costanti sono nomi di file e le operazioni trasformano una o più immagini (es. somma di immagini, applicazione di maschere). Le variabili rappresentano immagini, e la semantica produce immagini risultanti.

- **Forme Geometriche**: Sviluppare un linguaggio per operazioni su forme geometriche (es. cerchi, poligoni, forme irregolari), supportando operazioni come unione, intersezione, complemento, o altre ritenute interessanti. Ogni forma è descritta da punti e misure appropriate. Il risultato della valutazione semantica è una rappresentazione astratta delle figure risultanti (es: una lista di polilinee).

- **Operazioni su Grafi**: Implementare un linguaggio per grafi non diretti definiti come insiemi di coppie, supportando intersezione, unione e altre operazioni sui grafi. Le variabili possono denotare nodi o insiemi di nodi, e ci possono essere operazioni di "incollaggio" fra grafi diversi identificando nodi che devono essere identificati. Il risultato della valutazione è un grafo.

- **Composizione Musicale**: Creare un linguaggio per composizione musicale con note come costanti, e operazioni come concatenazione di battute, armonia (diverse note suonate contemporaneamente), creazione di accordi e trasposizione. Il risultato della valutazione è una sequenza di insiemi di note indiciata dal tempo.

- **Elaborazione di segnali audio**: Creare un linguaggio per manipolare file audio e applicare effetti, usando una libreria esistente, ad esempio delay, riverbero, ecc. In questo caso è interessante avere come valori nel dominio semantico le funzioni del tempo, che possano poi essere applicate ai parametri degli effetti per modularli (ad esempio: cambiare l'ampiezza del segnale in accordo con "sin(1/t)").

- **Modellazione 3D**: Progettare un linguaggio per descrivere complessi simpliciali (triangolazioni di poliedri) con trasformazioni come scala, rotazione, deformazione e composizione. Il risultato della valutazione è un complesso simpliciale.

- **Manipolazione di testi**: Sviluppare un linguaggio per operazioni su testo che includa concatenazione, sostituzione di stringhe per espressioni, ripetizione k volte e altre operazioni. La valutazione produce il testo finale.

- **Altro**: qualunque altro argomento legato a matematica, informatica o produzione di contenuti, scelto dai candidati.

**In alternativa**, il progetto può essere legato al programma visto nella parte teorica del corso: ad esempio implementare un model checker, un linguaggio di processi interattivi, o argomenti più teorici. In questo caso va discusso prima con il docente.

### 2. Requisiti

L'implementazione del DSL deve includere:

- **Domini Semantici**: tipi appropriati per i valori del dominio, per l'ambiente e per lo store
- **Interprete**: un interprete basato su ambienti che valuti i programmi DSL a partire dall'AST
- **Operatori di dominio**: in quantità e varietà sufficienti a scrivere esempi significativi
- **Programmi di Esempio**: vari programmi di esempio nel DSL, anche comprendenti iterazione o ricorsione
- **Visualizzazione o interazione**: un modo di presentare i risultati all'utente. Il codice della visualizzazione non è oggetto di valutazione puntuale: interessa come il progetto riesce a rappresentare il dominio e a rendere comprensibili gli operatori

### 3. Esempi

Gli esempi devono essere significativi, non solo "utili": devono mostrare cosa il linguaggio permette di esprimere nel suo dominio, usando insieme i suoi costrutti e i suoi operatori. Nell'insieme, devono coprire le funzionalità del linguaggio.

## Linee Guida per la Consegna

- I progetti si svolgono preferibilmente in coppia, ma possono essere svolti anche individualmente.
- Il codice deve essere ben documentato con spiegazioni chiare delle decisioni di progettazione, anche se non si richiede di commentare il codice riga per riga (anzi, si sconsiglia di farlo).
- Includere un file README.md scritto a mano, chiaro e semplice, di 2-3 pagine al massimo, che descriva il dominio, gli operatori di dominio, le scelte implementative, gli esempi, la visualizzazione o interazione con l'utente, e l'eventuale uso dell'AI.

## Uso dell'Intelligenza Artificiale

L'uso di strumenti di intelligenza artificiale non è vietato, ma va dichiarato nel README, indicando per cosa sono stati usati. Il contenuto deve comunque essere revisionato dai candidati, che ne sono responsabili. Non essere in grado di spiegare il contenuto dell'interprete (domini semantici, ambiente, store, valutazione delle espressioni e dei comandi, funzioni) è motivo di bocciatura.

## Esame Orale

Gli orali si svolgono tutti assieme, venerdì 22 gennaio 2027 oppure venerdì 5 febbraio 2027. L'esame orale consiste in una presentazione del progetto con slide, di circa 15 minuti (anche di più, se ritenuto necessario), con una demo. Seguono domande dei docenti, che possono toccare anche gli aspetti del linguaggio visti nel corso: gestione della memoria, scoping, primitive e operatori del linguaggio, ecc.

L'orale serve anche a verificare che il progetto sia stato svolto personalmente e che la sua struttura sia ben compresa. Nei progetti in coppia la valutazione è individuale: chi mostra chiaramente di non conoscere il progetto può non superare l'esame indipendentemente dall'altro.

## Criteri di Valutazione

Per superare l'esame sono necessari:

- **Correttezza**: i costrutti del linguaggio fanno quello che devono
- **Aderenza ai principi e alla base matematica del corso**
- **README**: scritto a mano, chiaro e semplice, come descritto sopra, con la dichiarazione dell'uso dell'AI
- **Saper spiegare l'interprete**: domini semantici, ambiente, store, valutazione, funzioni

Bug o errori semplici non sono motivo di bocciatura.

Il voto è determinato da:

- **Completezza**: costrutti e operatori sufficienti per utilizzare il linguaggio in esempi significativi
- scelta di un dominio applicativo non banale
- chiarezza della documentazione e del README
- completezza degli esempi rispetto alle funzionalità del linguaggio (gli esempi devono contenere anche iterazione o ricorsione)
- quantità e varietà degli operatori
- come la visualizzazione o l'interazione rappresenta il dominio e rende comprensibili gli operatori
- qualità della presentazione orale

La valutazione non segue un punteggio per voce, ma è un giudizio complessivo: prima si verifica che il progetto sia corretto e aderente ai principi del corso, poi si valuta quanto il linguaggio sia completo e usabile nel suo dominio, e quanto bene sia documentato e presentato.

## Linguaggi e Strumenti

- La scelta del linguaggio di programmazione è lasciata allo studente. Python 3.12+ è il linguaggio utilizzato nel corso.
- È possibile e consigliabile utilizzare librerie standard appropriate al dominio per i calcoli nel dominio semantico (es. primitive di imaging), ma l'elaborato deve essere svolto in autonomia.

## NOTE

- Il repository con i materiali del corso è disponibile all'indirizzo: https://github.com/vincenzoml/PLDW
- Il progetto dell'anno scorso è in [`project-2025/`](../project-2025/README.md).
- Per qualunque chiarimento contattare il docente all'indirizzo e-mail vincenzo.ciancia@isti.cnr.it

## SCADENZA

- Consegna del progetto: venerdì 15 gennaio 2027.
- Orali: venerdì 22 gennaio 2027 oppure venerdì 5 febbraio 2027.
