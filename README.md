# Test Cadena – Python, C# y AWS/DevOps

Este repositorio contiene las soluciones del test técnico: ejercicios de Python y C#, y respuestas conceptuales sobre AWS y DevOps.

## Estructura

```
test-cadena/
├── python/
│   └── suma_primos.py       # Suma de números primos en una lista
├── csharp/
│   └── Palindromo/          # Detección de palíndromos desde consola
│       ├── Palindromo.csproj
│       └── Program.cs
├── docs/
│   └── respuestas-aws-devops.md   # Preguntas conceptuales AWS/DevOps
└── README.md
```

---

## 1. Ejercicio Python – Suma de primos

**Requisitos:** Python 3.x (probado con 3.x).

La función `suma_primos(numeros)` recibe una lista de enteros y devuelve la suma de todos los números primos. Incluye manejo de errores (tipo no lista, elementos no enteros) y es eficiente para listas grandes (primalidad hasta √n).

**Ejecutar el ejemplo del enunciado:**

```bash
python3 python/suma_primos.py
```

Salida esperada: `Entrada: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` → `Salida: 17`.

**Uso desde código:**

```python
from suma_primos import suma_primos

resultado = suma_primos([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])  # 17
```

---

## 2. Ejercicio C# – Palíndromo

**Requisitos:** .NET 8 SDK (o compatible con el `.csproj`).

El programa lee una línea desde la consola e indica si es un palíndromo, ignorando espacios, puntuación y mayúsculas/minúsculas. Usa dos índices (inicio/fin) para no crear cadenas invertidas y ahorrar memoria en cadenas largas.

**Compilar y ejecutar:**

```bash
cd csharp/Palindromo
dotnet build
dotnet run
```

Luego escribe la frase y pulsa Enter. Ejemplo:

- Entrada: `A man a plan a canal Panama`  
- Salida: `True`

**Probar con echo (sin interacción):**

```bash
echo "A man a plan a canal Panama" | dotnet run --project csharp/Palindromo
```

---

## 3. Respuestas AWS y DevOps

El documento [docs/respuestas-aws-devops.md](docs/respuestas-aws-devops.md) incluye:

1. Diferencias entre **Amazon RDS** y **Amazon DynamoDB** y casos de uso.
2. **AWS Lambda** y computación serverless, con ejemplo en C# y Python.
3. **Cultura DevOps** y uso de CodeCommit, CodeBuild, CodeDeploy y CodePipeline.
4. **CI/CD** con CodePipeline y CodeBuild, con ejemplo de `buildspec.yml`.
5. **Amazon S3**: concepto, casos de uso y fragmentos para subir y recuperar archivos (C# y Python).

Abre el archivo en cualquier visor Markdown para leer las respuestas y los fragmentos de código.
