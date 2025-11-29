# Crea un programa que 
# solicita al usuario que ingrese su edad, 
# luego determina su clasificación de edad (niño, adolescente, adulto, adulto mayor) y proporciona detalles adicionales utilizando la expresión match para una clasificación más específica de acuerdo a su edad.

def clasificar_edad_detallada(edad):
    """
    Función que usa match para clasificación específica por edad
    """
    match edad:
        # Bebés y primera infancia
        case edad if 0 <= edad <= 2:
            return "Bebé", "Etapa de desarrollo básico y crecimiento rápido"
        case edad if 3 <= edad <= 5:
            return "Primera infancia", "Desarrollo del lenguaje y habilidades motoras"
        
        # Niñez
        case edad if 6 <= edad <= 8:
            return "Niño pequeño", "Inicio de la educación primaria"
        case edad if 9 <= edad <= 12:
            return "Niño", "Desarrollo de habilidades sociales y académicas"
        
        # Adolescencia
        case edad if 13 <= edad <= 15:
            return "Adolescente temprano", "Cambios físicos y emocionales intensos"
        case edad if 16 <= edad <= 17:
            return "Adolescente medio", "Búsqueda de identidad y mayor independencia"
        case edad if 18 <= edad <= 19:
            return "Adolescente tardío", "Transición hacia la adultez"
        
        # Adultez
        case edad if 20 <= edad <= 29:
            return "Adulto joven", "Establecimiento profesional y personal"
        case edad if 30 <= edad <= 39:
            return "Adulto", "Consolidación de carrera y familia"
        case edad if 40 <= edad <= 49:
            return "Adulto medio", "Madurez profesional y experiencia"
        case edad if 50 <= edad <= 59:
            return "Adulto maduro", "Plenitud profesional y sabiduría"
        
        # Adulto mayor
        case edad if 60 <= edad <= 69:
            return "Adulto mayor joven", "Transición hacia la jubilación"
        case edad if 70 <= edad <= 79:
            return "Adulto mayor", "Disfrute de la experiencia acumulada"
        case edad if 80 <= edad <= 89:
            return "Adulto mayor avanzado", "Sabiduría y legado familiar"
        case edad if edad >= 90:
            return "Longevo", "Testimonio viviente de la historia"
        
        # Casos especiales
        case _:
            return "Edad inválida", "Por favor ingresa una edad válida"

def clasificar_edad_general(edad):
    """
    Función que clasifica la edad en categorías generales
    """
    if edad < 0:
        return "Edad inválida"
    elif 0 <= edad <= 12:
        return "Niño"
    elif 13 <= edad <= 17:
        return "Adolescente"
    elif 18 <= edad <= 59:
        return "Adulto"
    elif edad >= 60:
        return "Adulto mayor"

def main():
    """
    Función principal del programa
    """
    print("🎯 CLASIFICADOR DE EDADES 🎯")
    print("=" * 40)
    
    try:
        # Solicitar la edad al usuario
        edad_input = input("Por favor, ingresa tu edad: ")
        edad = int(edad_input)
        
        # Validar que la edad sea un número positivo
        if edad < 0:
            print("❌ Error: La edad no puede ser negativa.")
            return
        
        if edad > 150:
            print("⚠️  Advertencia: Edad muy elevada, pero continuemos...")
        
        # Clasificación general
        categoria_general = clasificar_edad_general(edad)
        print(f"\n📊 CLASIFICACIÓN GENERAL:")
        print(f"Categoría: {categoria_general}")
        
        # Clasificación detallada usando match
        categoria_especifica, descripcion = clasificar_edad_detallada(edad)
        print(f"\n🔍 CLASIFICACIÓN DETALLADA:")
        print(f"Subcategoría: {categoria_especifica}")
        print(f"Descripción: {descripcion}")
        
        # Información adicional basada en la categoría
        print(f"\n💡 INFORMACIÓN ADICIONAL:")
        match categoria_general:
            case "Niño":
                print("• Etapa de crecimiento y aprendizaje fundamental")
                print("• Desarrollo de habilidades básicas")
                print("• Necesita supervisión y cuidado constante")
            
            case "Adolescente":
                print("• Período de cambios físicos y emocionales")
                print("• Desarrollo de la identidad personal")
                print("• Búsqueda de independencia")
            
            case "Adulto":
                print("• Responsabilidades laborales y familiares")
                print("• Toma de decisiones importantes")
                print("• Contribución activa a la sociedad")
            
            case "Adulto mayor":
                print("• Experiencia y sabiduría acumulada")
                print("• Tiempo para disfrutar logros")
                print("• Transmisión de conocimientos")
            
            case _:
                print("• Consulta con un profesional si tienes dudas")
        
        print(f"\n🎉 ¡Gracias por usar el clasificador de edades!")
        
    except ValueError:
        print("❌ Error: Por favor ingresa un número válido para la edad.")
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrumpido por el usuario. ¡Hasta luego!")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

# Ejecutar el programa
if __name__ == "__main__":
    main()