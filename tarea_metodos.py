def calcular_promedio(nota1, nota2):
    promedio = (nota1 + nota2) / 2
    return promedio
def main():
    nota_programación = 85.5
    nota_tecnología = 92.0
    resultado_promedio= calcular_promedio(nota_programación, nota_tecnología)
    print(f"El promedio de las notas es:{resultado_promedio}")
if __name__ == "__main__":
    main()