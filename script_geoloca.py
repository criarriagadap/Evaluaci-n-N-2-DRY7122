import requests
import urllib.parse

# Endpoints de GraphHopper
geocode_url = "https://graphhopper.com/api/1/geocode?"
route_url = "https://graphhopper.com/api/1/route?"

# REEMPLAZA ESTO CON TU TOKEN DE GRAPHHOPPER
key = "3d259e85-1de0-49c0-a8d3-3b4a4e8140d8"

while True:
    print("\n=================================================")
    print("Ingrese 'q' en Origen o Destino para salir.")
    
    # Solicitud de ciudades
    origen = input("Ciudad de Origen: ")
    if origen.lower() == "q":
        print("Saliendo del programa...")
        break
        
    destino = input("Ciudad de Destino: ")
    if destino.lower() == "q":
        print("Saliendo del programa...")
        break

    # 1. Geocodificación
    url_origen = geocode_url + urllib.parse.urlencode({"q": origen, "limit": "1", "key": key})
    datos_origen = requests.get(url_origen).json()

    url_destino = geocode_url + urllib.parse.urlencode({"q": destino, "limit": "1", "key": key})
    datos_destino = requests.get(url_destino).json()

    # Validar que ambas ciudades existan
    if "hits" in datos_origen and len(datos_origen["hits"]) > 0 and "hits" in datos_destino and len(datos_destino["hits"]) > 0:
        lat_origen = datos_origen["hits"][0]["point"]["lat"]
        lng_origen = datos_origen["hits"][0]["point"]["lng"]
        
        lat_destino = datos_destino["hits"][0]["point"]["lat"]
        lng_destino = datos_destino["hits"][0]["point"]["lng"]

        # 2.Trazar el viaje 
        parametros_ruta = {
            "point": [f"{lat_origen},{lng_origen}", f"{lat_destino},{lng_destino}"],
            "vehicle": "car",
            "locale": "es",
            "instructions": "true",
            "key": key
        }
        
        url_ruta = route_url + urllib.parse.urlencode(parametros_ruta, doseq=True)
        datos_ruta = requests.get(url_ruta).json()

        if "paths" in datos_ruta:
            ruta = datos_ruta["paths"][0]
            
            # Extracción y conversión de datos
            distancia_km = ruta["distance"] / 1000.0
            tiempo_ms = ruta["time"]
            
            # Cálculo de tiempo en horas, minutos y segundos
            segundos_totales = int(tiempo_ms / 1000)
            horas = segundos_totales // 3600
            minutos = (segundos_totales % 3600) // 60
            segundos = segundos_totales % 60
            
            # Cálculo de combustible (Asumiendo 12 km/l)
            combustible_litros = distancia_km / 12.0

            # Impresión de los resultados con 2 decimales
            print("\n=================================================")
            print(f"Viaje desde {origen.capitalize()} hasta {destino.capitalize()}")
            print(f"Distancia Total       : {distancia_km:.2f} km")
            print(f"Duración              : {horas:02d} horas, {minutos:02d} minutos, {segundos:02d} segundos")
            print(f"Combustible Requerido : {combustible_litros:.2f} litros")
            print("=================================================")
            
            # Narrativa del viaje
            print("Narrativa del viaje:")
            for instruccion in ruta["instructions"]:
                distancia_paso = instruccion["distance"] / 1000.0
                print(f"- {instruccion['text']} ({distancia_paso:.2f} km)")
            print("=================================================\n")
        else:
            print("\n[Error] No se pudo trazar una ruta entre estas ubicaciones.")
    else:
        print("\n[Error] Una de las ciudades no es válida. Intente de nuevo.")
