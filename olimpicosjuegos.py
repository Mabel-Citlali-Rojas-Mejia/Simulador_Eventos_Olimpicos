import random

class Participant:
    def __init__(self, name, country):
        self.name=name
        self.country=country
        
    def __eq__(self, other:  object)->bool:
        if isinstance(other, Participant):
            return self.name == other.name and self.country ==other.country
        return False
    def __hash__(self)->int:
        return hash(self.name, self.country)
    
class Olympics:
    def __init__(self):
        self.events=[]
        self.participantes={}
        self.event_results={}
        self.country_results={}

    def register_event(self):
        event = input("Introduce el nombre del evento deportivo: ").strip()
        if event in self.events:
            print(f"El evento {event} ya esta registrado.")
        else:
            self.events.append(event)
            print(f"El evento {event} registrado correctamente.")
    
    def register_participant(self):
       if not self.events:
           print("No hay eventos registrados. Por favor, registra uno primero. ")
           return
       name=input("Introduce el nombre del participante: ").strip()
       country=input("Introduce el país del participante: ").strip()
       participant= Participant(name,country)
    
       print("Eventos disponibles:")
       for index, event in enumerate(self.events):
           print(f"{index + 1}.{event}")

       event_choice = int(input("Selecciona el número del evento para asignarlo al participante: ")) -1
       if 0 <= event_choice < len(self.events):
         event = self.events[event_choice]
         if event not in self.participantes:
          self.participantes[event] = []  # inicializar lista
         if participant in self.participantes[event]:
          print(f"El participante {name} de {country} ya está registrado en {event}")
         else:
          self.participantes[event].append(participant)
          print(f"El participante {name} de {country} se ha registrado en {event}")
       else:
        print("Selección de evento deportivo inválido. El participante no se ha registrado.")
   

    def simulate_events(self):
        if not self.events:
            print("No hay eventos registrados. Por favor, registrar uno primero.")
            return
        for event in self.events:
            if len (self.participantes[event])< 3:
                print(f"Vo hay participantes suficientes para simular el evento {event} (minimo 3).")
                continue

            event_participants = random.sample(self.participantes[event], 3)
            random.shuffle(event_participants)

            gold, silver, bronze =event_participants
            self.event_results[event]=[gold,silver,bronze]
            
            self.update_country_results(gold.country,"gold")
            self.update_country_results(silver.country,"silver")
            self.update_country_results(bronze.country,"bronze")
            print(f"Simulación del evento: {event}")
            print(f"Oro:{gold.name} ({gold.country}) ")
            print(f"Plata:{silver.name} ({silver.country}) ")
            print(f"Bronce:{bronze.name} ({bronze.country}) ")

    def update_country_results(self, country,medal):
        if country not in self.country_results:
            self.country_results[country]={
                "gold":0, "silver":0, "bronze":0
            }
        self.country_results[country][medal] +=1

    def show_report(self):
        print("Informe juegos Olimpicos:")
        if self.event_results:
      
            for event, winners in self.event_results.items():
              print (f"Evento: {event}")
              print(f"Oro:{winners[0].name} ({winners[0].country}) ")
              print(f"Plata:{winners[1].name} ({winners[1].country}) ")
              print(f"Bronce:{winners[2].name} ({winners[2].country}) ")
        else:
            print("No hay resultados de eventos.")
        if self.country_results:
            for country, medals in sorted(self.country_results.items(), key=lambda x:(x[1]["gold"], x[1]["silver"], x[1]["bronze"])):
                print(
                    f"{country}: Oro {medals['gold']}, Plata {medals['silver']}, Bronce {medals['bronze']}"
                )
        else:
            print("No hay medallas por país registradas.")

olympics = Olympics()

print("Simulador de Juegos Olimpicos")
while True:

    print()
    print("1. Registro de eventos")
    print("2. Registro de participantes")
    print("3. Simulación de eventos")
    print("4. Creación de informes")
    print("5. Salir del programa")

    option= input("Selecciona una acción: ")
    match option:
        case "1":
            olympics.register_event()
        case "2":
            olympics.register_participant()
        case "3":
            olympics.simulate_events()
        case "4":
             olympics.show_report()
        case "5":
            print(" Saliendo del programa...")
            break
        case _:
             print("Opción inválida. Por favor, selecciona una nueva.")
