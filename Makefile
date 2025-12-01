build: #Crea una imatge amb ubuntu 22.04 amb la configuració especificada al fitxer Dockerfile
	docker build -t test_tecnic:v1 .

run: # Executa l'imatge i accedeix automaticament de forma interactiva a la consola de comandes bash
	docker run -it --rm test_tecnic:v1 /bin/bash