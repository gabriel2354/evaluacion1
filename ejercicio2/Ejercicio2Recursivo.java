public class Ejercicio2Recursivo {

    // --- Función recursiva ---
    public static int sumaListaRecursiva(int[] lista, int n) {
        if (n <= 0) return 0; // Caso base
        return lista[n - 1] + sumaListaRecursiva(lista, n - 1);
    }

    // --- Función iterativa ---
    public static int sumaListaIterativa(int[] lista) {
        int suma = 0;
        for (int num : lista) {
            suma += num;
        }
        return suma;
    }

    public static void main(String[] args) {
        int[] numeros = {1, 2, 3, 4, 5};

        System.out.println("Lista: [1, 2, 3, 4, 5]");
        System.out.println("Suma recursiva: " + sumaListaRecursiva(numeros, numeros.length));
        System.out.println("Suma iterativa: " + sumaListaIterativa(numeros));
    }
}
