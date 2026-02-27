from clips import Environment

env = Environment()

env.build("""
(deftemplate usuario
   (slot objetivo (type STRING))
   (slot tiempo (type INTEGER))
   (slot pesas (type STRING))
   (slot equipo (type STRING)))
""")

env.build("""
(deftemplate resultado
   (slot tipo (type STRING)))
""")

# ---- Reglas del sistema experto ---- 

# Regla 1: Perder peso + tiempo < 30 → HIIT
env.build("""
(defrule regla-hiit
   (usuario (objetivo "perder peso")
            (tiempo ?t&:(< ?t 30)))
   =>
   (assert (resultado (tipo "HIIT"))))
""")

# Regla 2: Ganar fuerza + tiene pesas → Powerlifting
env.build("""
(defrule regla-powerlifting
   (usuario (objetivo "ganar fuerza")
            (pesas "si"))
   =>
   (assert (resultado (tipo "Powerlifting"))))
""")

# Regla 3: Flexibilidad + no tiene equipo → Yoga
env.build("""
(defrule regla-yoga
   (usuario (objetivo "flexibilidad")
            (equipo "no"))
   =>
   (assert (resultado (tipo "Yoga"))))
""")

# Regla por defecto
env.build("""
(defrule regla-default
   (not (resultado (tipo ?)))
   =>
   (assert (resultado (tipo "Entrenamiento Funcional General"))))
""")

# ---- Interfaz de usuario ---- 

print("Sistema experto con CLIPSPY (versión profesional)")

objetivo = input("¿Cuál es tu objetivo? (Perder peso / Ganar fuerza / Flexibilidad): ").lower()
tiempo = int(input("¿Cuántos minutos tienes disponibles?: "))
pesas = input("¿Tienes pesas? (si/no): ").lower()
equipo = input("¿Tienes algún equipo? (si/no): ").lower()

# ---- Resetear motor e insertar hecho ---- 

env.reset()

env.assert_string(
    f'(usuario (objetivo "{objetivo}") (tiempo {tiempo}) (pesas "{pesas}") (equipo "{equipo}"))'
)

# ---- Ejecutar motor de inferencia ----

env.run()

# ---- Obtener resultado ---- 

recomendacion = None

for fact in env.facts():
    if fact.template.name == "resultado":
        recomendacion = fact["tipo"]

# ---- Mostrar resultado ---- 

print("\nLa recomendación del sistema experto es:")
print("Tipo de entrenamiento:", recomendacion)

# ---- Mostrar ejercicios asociados ---- 

if recomendacion == "HIIT":
    ejercicios = [
        "Sentadillas con salto - 3x12 a 8",
        "Flexiones con toques de hombros - 3x12 a 8",
        "Zancadas con split - 3x12 a 8",
        "Burpees con giro 180° - 3x12 a 8",
        "Mountain Climbers - 3x12 a 8"
    ]

elif recomendacion == "Powerlifting":
    ejercicios = [
        "Sentadilla Goblet - 3x12 a 8",
        "Press de banca - 3x12 a 8",
        "Peso muerto - 3x12 a 8",
        "Press militar - 3x12 a 8"
    ]

elif recomendacion == "Yoga":
    ejercicios = [
        "Saludo al Sol",
        "Plancha isométrica",
        "Cobra (Bhujangasana)",
        "Mariposa (Baddha Konasana)"
    ]

else:
    ejercicios = [
        "Sentadillas sumo - 3x12 a 8",
        "Lagartijas - 3x12 a 8",
        "Plancha lateral - 30 seg por lado",
        "Abdominales elevación piernas - 3x12 a 8"
    ]

print("Ejercicios recomendados:")
for e in ejercicios:
    print("-", e)