# Progetto del corso di Linguaggi di Programmazione — anno accademico 2026/2027

**Scadenza:** 15 giorni prima dell'orale.

## In breve

Si progetta e si implementa un **linguaggio specifico di dominio** (DSL) per un dominio applicativo scelto da voi. Lo si presenta all'orale con **slide e una demo**, e si risponde alle domande dei docenti.

Il linguaggio deve seguire i principi del corso:

- **domini semantici chiari e ben definiti**: cosa può produrre un'espressione, cosa può stare in memoria, cosa può denotare un nome;
- **binding** dei nomi, con ambiente e store separati;
- **una regola di scoping chiara**: presumibilmente statica; se è un'altra, deve essere motivata dal dominio applicativo;
- **memoria gestita a stack**: ciò che un blocco dichiara non gli sopravvive;
- **strutture di controllo** (scelta e iterazione) e **funzioni**;
- **interpretazione sull'AST**: un interprete che calcola il significato di un programma a partire dal suo albero sintattico.

## 1. Il dominio applicativo: la scelta più importante

Il dominio decide quanto sarà interessante tutto il resto. Un buon dominio ha:

- **valori che sono cose, non numeri**: immagini, forme, grafi, melodie, suoni, testi, mesh 3D…;
- **operatori che combinano valori dello stesso tipo** e ne producono di nuovi (unire, sovrapporre, trasporre, incollare…), così che le espressioni si possano comporre;
- **un risultato che si vede o si sente**, e che si può mostrare durante la demo.

Un dominio è **banale** quando il linguaggio è una calcolatrice con i numeri rinominati, o quando ogni programma è una sola chiamata a una funzione di libreria. Usare librerie per i calcoli del dominio va bene, anzi è consigliato; ma gli operatori, la loro composizione e la semantica sono vostri.

Alcuni domini possibili (per altri, scrivete al docente):

- **Elaborazione di immagini**: le costanti sono nomi di file, le operazioni trasformano o combinano immagini (somma, maschere, filtri).
- **Forme geometriche**: cerchi, poligoni, forme irregolari, con unione, intersezione, complemento; il risultato è una rappresentazione delle figure (per esempio una lista di polilinee).
- **Grafi**: grafi come insiemi di coppie, con unione, intersezione, e "incollaggio" di grafi diversi identificando nodi.
- **Composizione musicale**: note come costanti, concatenazione di battute, accordi, armonia, trasposizione; il risultato è una sequenza di insiemi di note indicizzata dal tempo.
- **Segnali audio**: effetti (delay, riverbero…) su file audio, con funzioni del tempo come valori che modulano i parametri degli effetti.
- **Modellazione 3D**: complessi simpliciali con scala, rotazione, deformazione, composizione.
- **Testi**: concatenazione, sostituzione, ripetizione, e altre operazioni; il risultato è il testo finale.

### In alternativa: un progetto legato alla parte teorica

Il progetto può essere legato invece al programma della parte teorica del corso: per esempio un model checker, un linguaggio di processi interattivi, o argomenti più teorici. Va discusso prima con il docente, che concorda con voi cosa sostituisce i requisiti qui sotto.

## 2. Gli esempi: significativi, non solo "utili"

Gli esempi sono il modo in cui il linguaggio si giustifica. Un esempio **significativo**:

- produce un risultato che vale la pena guardare (o ascoltare) nel dominio, non un numero;
- usa più operatori di dominio *insieme*, non uno alla volta;
- usa le funzionalità del linguaggio per una ragione: una funzione perché un pezzo si ripete, una ricorsione o un `while` perché il risultato si costruisce per passi, un `let` perché un valore serve due volte;
- è abbastanza piccolo da poterlo spiegare all'orale riga per riga.

Un esempio che fa solo una cosa "utile" (caricare un file, applicare un filtro, salvarlo) non basta: mostra la libreria, non il linguaggio.

Richiesti:

- **almeno tre programmi di esempio**;
- **almeno uno con iterazione (`while`) o ricorsione**;
- nell'insieme, gli esempi devono usare tutte le funzionalità del linguaggio e una buona parte dei suoi operatori.

## 3. Requisiti dell'implementazione

- **Domini semantici**: i valori esprimibili, memorizzabili e denotabili, l'ambiente e lo store.
- **Interprete**: sull'AST, basato su ambienti, che segue le equazioni semantiche.
- **Visualizzazione o interazione**: il modo in cui l'utente vede i risultati (immagini, file audio, grafici, una pagina web, un REPL…).

Il linguaggio di programmazione dell'implementazione è a vostra scelta. Il corso usa Python 3.12+, che resta quello consigliato.

## 4. Il README

Un file `README.md` **scritto da voi, chiaro e semplice, di 2-3 pagine al massimo**, che descriva:

- il **dominio** e perché lo avete scelto;
- gli **operatori di dominio**: cosa fanno, su quali valori;
- le **scelte implementative**: domini semantici, ambiente e store, scoping, passaggio dei parametri, e cosa il linguaggio *non* sa fare;
- gli **esempi**: cosa calcola ciascuno e cosa mostra del linguaggio;
- la **visualizzazione / interazione** con l'utente, e come far girare il tutto.

Il README è necessario per superare l'esame.

## 5. L'orale

- Una **presentazione con slide di circa 15 minuti** (anche di più, se serve), con una **demo** del linguaggio.
- Poi **domande dei docenti**, sul progetto e sugli aspetti del linguaggio visti nel corso: gestione della memoria (ambiente, store, blocchi), scoping, closure, passaggio dei parametri, primitive e operatori, equazioni semantiche.

Una traccia possibile per le slide:

1. il dominio e i suoi valori;
2. gli operatori di dominio;
3. la sintassi, con un programma di esempio;
4. i domini semantici e le equazioni dei costrutti principali;
5. gli esempi, con i risultati;
6. la demo;
7. cosa il linguaggio non sa fare, e perché.

L'orale serve anche a verificare che il progetto sia vostro e che ne capiate ogni parte. Gli assistenti AI sono permessi mentre costruite; dovete però saper spiegare ogni primitiva, ogni esempio e ogni scelta.

## 6. Criteri di valutazione

**Per superare l'esame** servono:

- **correttezza**: i costrutti del linguaggio fanno ciò che devono;
- **aderenza ai principi e alla base matematica del corso**: domini semantici, binding, ambiente e store, una regola di scoping chiara, memoria a stack, interpretazione sull'AST secondo le equazioni;
- **il README**, come descritto sopra.

Senza questi l'esame non si supera. Errori o bug semplici, invece, non sono motivo di bocciatura.

**Il voto** dipende da:

- **completezza**: costrutti e operatori sufficienti per scrivere esempi significativi;
- **scelta di un dominio non banale**;
- **quantità e varietà degli operatori** di dominio;
- **completezza degli esempi** rispetto alle funzionalità del linguaggio (anche iterazione o ricorsione);
- **visualizzazione o interazione** con l'utente;
- **chiarezza** della documentazione e del README;
- **qualità della presentazione orale**: slide, demo, e risposte alle domande.

In pratica, la valutazione procede in due passi. Prima si verifica che il linguaggio sia corretto e costruito secondo i principi del corso: domini semantici ben definiti, un interprete sull'AST che separa ambiente e store, una regola di scoping chiara, costrutti che seguono le equazioni semantiche, e che sapete spiegare. Se questo c'è, ed è descritto in un README chiaro, l'esame è superato. Poi si decide il voto, con un giudizio complessivo e non con un punteggio per voce: conta soprattutto quanto il linguaggio sia davvero usabile nel suo dominio. Un dominio ricco, operatori vari che si compongono bene, ed esempi che mostrano risultati interessanti usando tutte le funzionalità del linguaggio valgono più di un linguaggio grande ma con esempi poveri. La presentazione e le risposte alle domande fanno parte della valutazione: un progetto ben capito e ben spiegato vale più di uno più esteso ma che non sapete raccontare.

## Consegna

- Il progetto si svolge preferibilmente **in coppia**, ma è ammesso anche individualmente.
- In coppia, ciascuno deve conoscere tutto il progetto, non solo la propria parte: la valutazione è individuale, e chi mostra chiaramente di non conoscere il progetto può non superare l'esame anche se l'altro lo supera.
- Si consegna il repository con codice, esempi, README e slide.
- Scadenza: 15 giorni prima dell'orale, da concordare con il docente.

## Riferimenti

- Materiale del corso: https://github.com/vincenzoml/PLDW — slide online: https://vincenzoml.github.io/PLDW/
- Progetto dell'anno scorso: [`project-2025/`](../project-2025/README.md)
- Per chiarimenti: vincenzo.ciancia@isti.cnr.it
