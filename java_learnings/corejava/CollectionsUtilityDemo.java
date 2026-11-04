package corejava;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class CollectionsUtilityDemo {

    public static void main(String[] args) {

        List<Integer> numbers = new ArrayList<>();

        numbers.add(50);
        numbers.add(10);
        numbers.add(40);
        numbers.add(20);
        numbers.add(10);


        System.out.println("Original:");

        System.out.println(numbers);


        // ========================================
        // sort()
        // ========================================

        Collections.sort(numbers);

        System.out.println("\nSorted:");

        System.out.println(numbers);


        // ========================================
        // reverse()
        // ========================================

        Collections.reverse(numbers);

        System.out.println("\nReversed:");

        System.out.println(numbers);


        // ========================================
        // max()
        // ========================================

        System.out.println(
                "\nMaximum: "
                + Collections.max(numbers)
        );


        // ========================================
        // min()
        // ========================================

        System.out.println(
                "Minimum: "
                + Collections.min(numbers)
        );


        // ========================================
        // frequency()
        // ========================================

        System.out.println(
                "Frequency of 10: "
                + Collections.frequency(numbers, 10)
        );


        // ========================================
        // shuffle()
        // ========================================

        Collections.shuffle(numbers);

        System.out.println("\nShuffled:");

        System.out.println(numbers);
    }
}