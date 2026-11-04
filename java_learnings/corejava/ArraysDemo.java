package corejava;
import java.util.Arrays;

public class ArraysDemo {

    public static void main(String[] args) {

        // ==========================================
        // 1. Declaration
        // ==========================================

        int[] numbers = {10, 20, 30, 40, 50};

        System.out.println("--- Original Array ---");

        System.out.println(Arrays.toString(numbers));


        // ==========================================
        // 2. Accessing Elements
        // ==========================================

        System.out.println("\n--- Access Elements ---");

        System.out.println("First Element: " + numbers[0]);
        System.out.println("Last Element: " + numbers[numbers.length - 1]);


        // ==========================================
        // 3. Updating Elements
        // ==========================================

        System.out.println("\n--- Update Element ---");

        numbers[2] = 100;

        System.out.println(Arrays.toString(numbers));


        // ==========================================
        // 4. Length
        // ==========================================

        System.out.println("\n--- Array Length ---");

        System.out.println(numbers.length);


        // ==========================================
        // 5. Traversing using for loop
        // ==========================================

        System.out.println("\n--- for Loop ---");

        for (int i = 0; i < numbers.length; i++) {
            System.out.println(numbers[i]);
        }


        // ==========================================
        // 6. Enhanced for loop
        // ==========================================

        System.out.println("\n--- Enhanced for Loop ---");

        for (int num : numbers) {
            System.out.println(num);
        }


        // ==========================================
        // 7. Sorting
        // ==========================================

        System.out.println("\n--- Sorting ---");

        int[] values = {40, 10, 90, 20, 60};

        Arrays.sort(values);

        System.out.println(Arrays.toString(values));


        // ==========================================
        // 8. Binary Search
        // ==========================================

        System.out.println("\n--- Binary Search ---");

        int index = Arrays.binarySearch(values, 60);

        System.out.println("Index: " + index);


        // ==========================================
        // 9. Copy Array
        // ==========================================

        System.out.println("\n--- Copy Array ---");

        int[] copy = Arrays.copyOf(values, values.length);

        System.out.println(Arrays.toString(copy));


        // ==========================================
        // 10. Fill
        // ==========================================

        System.out.println("\n--- Fill ---");

        int[] filled = new int[5];

        Arrays.fill(filled, 7);

        System.out.println(Arrays.toString(filled));


        // ==========================================
        // 11. Equals
        // ==========================================

        System.out.println("\n--- Equals ---");

        int[] arr1 = {1, 2, 3};
        int[] arr2 = {1, 2, 3};

        System.out.println(Arrays.equals(arr1, arr2));


        // ==========================================
        // 12. Min & Max
        // ==========================================

        System.out.println("\n--- Min & Max ---");

        int min = values[0];
        int max = values[0];

        for (int value : values) {

            if (value < min)
                min = value;

            if (value > max)
                max = value;
        }

        System.out.println("Minimum: " + min);
        System.out.println("Maximum: " + max);


        // ==========================================
        // 13. Sum & Average
        // ==========================================

        System.out.println("\n--- Sum & Average ---");

        int sum = 0;

        for (int value : values) {
            sum += value;
        }

        double average = (double) sum / values.length;

        System.out.println("Sum: " + sum);
        System.out.println("Average: " + average);
    }
}