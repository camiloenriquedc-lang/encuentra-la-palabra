# Crear un diccionario
meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "ROFL": "Una respuesta a una broma muy divertida",
    "SHEESH": "Una expresión de desaprobación",
    "CREEPY": "Algo aterrador o espeluznante",
    "AGGRO": "Ponerse agresivo o enojado"
}

# Repetir el programa 5 veces
for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

    if word in meme_dict:
        print(meme_dict[word])
    else:
        print("En este momento no hay información")
