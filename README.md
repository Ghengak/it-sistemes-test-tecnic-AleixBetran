# Visió general

Tria les eines que et siguin més còmodes per tal de solucionar aquests problemes. Les tasques estan dissenyades per testejar la teva habilitat de treballar amb dades i scripts, amb l’objectiu de mostrar les teves capacitats per entrar a l’equip tècnic de sistemes de l’ICGC.

# Exercici

La companyia proveïdora d'eines ACME Inc. realitza les seves operacions a través de tres fitxers CSV:

1. `customers.csv` conté la informació sobre els clients:
    * `id` número d'identificació del client
    * `firstname` el nom del client
    * `lastname` el cognom del client
2. `products.csv` conté la informació del producte:
    * `id` número d'identificació del producte
    * `name` nom del producte
    * `cost` cost del producte en euros
3. `orders.csv` conté la informació de les comandes:
    * `id` numero d'identificació de comanda
    * `customer` número d'identificació del client que ha fet la comanda
    * `products` llistat d'identificadors de producte separats per espais de la comanda

Gestionar manualment aquests fitxers és difícil i pot induir a errors humans. Ens han demanat si els podries ajudar a aportar una solució per facilitar-los la feina.

### Detalls de la solució de les tasques
1. ### Eines
    * Python 3.10.12 - Llenguatge de scripting molt versatil de base amb l'afegit de poder utilitzar moduls adicionals per optimitzar codi/ús. 
    * Docker 29.1.1 - Entorn de context per executar les solucions de les tasques (Imatge base utilitzada Ubuntu 24.04)
    * Make - Simplificació de les comandes utilitzades per a fer el build / run de la imatge i el contenidor de Docker

2. ### Arquitectura de fitxers / aplicatiu
    * Scripts de python per les solucions: `tasca1.py`, `tasca2.py`, `tasca3.py` - separat en 3 fitxers diferents per a que cada tasca sigui independent, cada script es una funció en cas de utilizar-se en altres situacions fent un simple import.

    * Utilitats
        * `functions.py` contè dos funcions: Aquestes funcions s'han creat en un fitxer a part ja que son utilitzades en cada una de les tasques, aixì queden separades en una biblioteca on només hi han utilitats, també al ser funcions evita la repetició de codi innecessaria.
            * getDataFromCSV - Converteix les dades d'un fitxer CSV al format de llista de python eliminant la capçalera.
            * writeDataToCSV - Converteix una llista de python en un fitxer CSV.
        * `tests.py` Executa 3 tests unitaris per a cada una de les tasques i valida que el resultat i els fitxers generats per aquests son correctes.

3. ### Execució de la solució
    * Requisits: Un OS que tingui instalat docker i make
    * Des de el mateix directory importat del respositori de git executar les següesnts comandes:
        1. make build
        2. make run
        3. Al fer run, automaticament apareix la consola de comandes del context del contenidor
            * python3 tests.py
            * python3 tasca1.py
            * python3 tasca2.py
            * python3 tasca3.py

### Tasca 1

Actualment `orders.csv` no conté el total del cost de la comanda.

Necessitem utilitzar les dades d’aquests fitxers per generar el fitxer `order_prices.csv` amb les següents columnes:
* `id` número d'identificació de la comanda
* `euros` cost total en euros de la comanda

### Tasca 2

El departament de màrqueting vol saber quins clients tenen interès en cada producte. Ens han demanat el fitxer `product_customers.csv` que, per a cada producte, contingui un llistat dels clients que l’han comprat: 
* `id` número d'identificació del producte
* `customer_ids` llistat separat per espais amb els identificadors dels clients que han comprat el producte

### Tasca 3

Per tal d’avaluar els nostres clients, necessitem el fitxer `customer_ranking.csv`, que conté les següents columnes, ordenades de forma descendent pel camp `total_euros`:
* `id` número d'identificació del client
* `firstname` nom del client
* `lastname` cognom del client
* `total_euros` total en euros que aquest client ha gastat en productes

### Instruccions d'entrega

1. Fer un fork d'aquest repositori a la teva compte de GitHub o qualsevol altre gestor de git.
2. Implementar la teva solució.
3. Crear una pull request en el teu repositori on has fer el fork amb la teva solució.
4. Assegure't que en el pull request hi hagin instruccions clares i l'explicació del fil que has seguit per a resoldre el problema.
