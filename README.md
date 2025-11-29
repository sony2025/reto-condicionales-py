# 🎯 Clasificador de Edades - Python

## 📋 Descripción del Proyecto

Este programa es una solución al reto de crear un clasificador de edades en Python que:

- Solicita al usuario que ingrese su edad
- Determina su clasificación de edad (niño, adolescente, adulto, adulto mayor)
- Proporciona detalles adicionales utilizando la expresión `match` para una clasificación más específica

## ✨ Características

### 🔍 Funcionalidades Principales:
- **Clasificación General**: Utiliza condicionales tradicionales (`if/elif/else`)
- **Clasificación Detallada**: Implementa `match` (Python 3.10+) para subcategorías específicas
- **Interfaz Amigable**: Diseño visual con emojis y formato atractivo
- **Manejo de Errores**: Validación robusta de entradas del usuario
- **Información Adicional**: Descripciones detalladas para cada etapa de vida

### 📊 Categorías de Edad:

#### Clasificación General:
- **Niño**: 0-12 años
- **Adolescente**: 13-17 años
- **Adulto**: 18-59 años
- **Adulto Mayor**: 60+ años

#### Clasificación Detallada (usando `match`):
- Bebé (0-2 años)
- Primera infancia (3-5 años)
- Niño pequeño (6-8 años)
- Niño (9-12 años)
- Adolescente temprano (13-15 años)
- Adolescente medio (16-17 años)
- Adolescente tardío (18-19 años)
- Adulto joven (20-29 años)
- Adulto (30-39 años)
- Adulto medio (40-49 años)
- Adulto maduro (50-59 años)
- Adulto mayor joven (60-69 años)
- Adulto mayor (70-79 años)
- Adulto mayor avanzado (80-89 años)
- Longevo (90+ años)

## 🚀 Cómo Ejecutar

### Requisitos:
- Python 3.10 o superior (para usar `match`)

### Ejecución:
```bash
python3 reto-condicionales.py
```

## 💻 Ejemplo de Uso

```
🎯 CLASIFICADOR DE EDADES 🎯
========================================
Por favor, ingresa tu edad: 25

📊 CLASIFICACIÓN GENERAL:
Categoría: Adulto

🔍 CLASIFICACIÓN DETALLADA:
Subcategoría: Adulto joven
Descripción: Establecimiento profesional y personal

💡 INFORMACIÓN ADICIONAL:
• Responsabilidades laborales y familiares
• Toma de decisiones importantes
• Contribución activa a la sociedad

🎉 ¡Gracias por usar el clasificador de edades!
```

## 🛠️ Tecnologías Utilizadas

- **Python 3.10+**
- **Match-Case** (Nuevas características de Python)
- **Manejo de Excepciones**
- **Funciones Modulares**

## 📝 Estructura del Código

- `clasificar_edad_general()`: Clasificación básica con condicionales
- `clasificar_edad_detallada()`: Clasificación específica con `match`
- `main()`: Función principal que maneja la interfaz y flujo del programa

## 🎯 Objetivos de Aprendizaje Cumplidos

✅ Uso de condicionales (`if/elif/else`)  
✅ Implementación de `match-case` (Python 3.10+)  
✅ Manejo de excepciones y validación de entrada  
✅ Estructura modular con funciones  
✅ Interfaz de usuario amigable  
✅ Documentación del código  

## 👨‍💻 Autor

Proyecto desarrollado como parte del aprendizaje de Python y estructuras condicionales.

---
*Este proyecto demuestra el uso práctico de condicionales y la nueva sintaxis `match` de Python para crear aplicaciones interactivas.*