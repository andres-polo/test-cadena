using System.Text.RegularExpressions;

while (true)
{
    Console.Write("Ingrese la frase a validar (o 'salir' para terminar): ");
    string? entrada = Console.ReadLine();

    if (string.IsNullOrWhiteSpace(entrada))
    {
        Console.WriteLine("No es palíndromo");
        Console.WriteLine();
        continue;
    }

    if (entrada.Trim().Equals("salir", StringComparison.OrdinalIgnoreCase))
    {
        Console.WriteLine("Hasta luego.");
        break;
    }

    bool resultado = EsPalindromo(entrada);
    Console.WriteLine(resultado ? "Es palíndromo" : "No es palíndromo");
    Console.WriteLine();
}

static string Normalizar(string texto)
{
    // Solo caracteres alfanuméricos, en minúsculas (ignora espacios y puntuación)
    string soloAlfanumericos = Regex.Replace(texto, @"[^a-zA-Z0-9]", "");
    return soloAlfanumericos.ToLowerInvariant();
}

static bool EsPalindromo(string texto)
{
    string normalizado = Normalizar(texto);
    if (normalizado.Length == 0)
        return false;

    int i = 0;
    int j = normalizado.Length - 1;

    while (i < j)
    {
        if (normalizado[i] != normalizado[j])
            return false;
        i++;
        j--;
    }

    return true;
}
