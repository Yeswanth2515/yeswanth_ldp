package corejava;

import java.util.ArrayList;
import java.util.List;

public class CollectionsDemo {

    public static void main(String[] args) {

        // Creating ArrayList using List interface

        List<String> languages = new ArrayList<>();


        // ========================================
        // add()
        // ========================================

        languages.add("Java");
        languages.add("Python");
        languages.add("JavaScript");
        languages.add("Java");

        System.out.println("--- Original List ---");

        System.out.println(languages);


        // ========================================
        // get()
        // ========================================

        System.out.println("\n--- get() ---");

        System.out.println(
                "First element: " + languages.get(0)
        );


        // ========================================
        // set()
        // ========================================

        languages.set(1, "C++");

        System.out.println("\n--- set() ---");

        System.out.println(languages);


        // ========================================
        // contains()
        // ========================================

        System.out.println("\n--- contains() ---");

        System.out.println(
                languages.contains("Java")
        );


        // ========================================
        // size()
        // ========================================

        System.out.println("\n--- size() ---");

        System.out.println(languages.size());


        // ========================================
        // indexOf()
        // ========================================

        System.out.println("\n--- indexOf() ---");

        System.out.println(
                languages.indexOf("Java")
        );


        // ========================================
        // lastIndexOf()
        // ========================================

        System.out.println("\n--- lastIndexOf() ---");

        System.out.println(
                languages.lastIndexOf("Java")
        );


        // ========================================
        // remove by index
        // ========================================

        languages.remove(2);

        System.out.println("\n--- Remove by index ---");

        System.out.println(languages);


        // ========================================
        // remove by value
        // ========================================

        languages.remove("Java");

        System.out.println("\n--- Remove by value ---");

        System.out.println(languages);


        // ========================================
        // Enhanced for loop
        // ========================================

        System.out.println("\n--- Traversing List ---");

        for (String language : languages) {

            System.out.println(language);
        }


        // ========================================
        // isEmpty()
        // ========================================

        System.out.println("\n--- isEmpty() ---");

        System.out.println(languages.isEmpty());


        // ========================================
        // clear()
        // ========================================

        languages.clear();

        System.out.println("\n--- clear() ---");

        System.out.println(languages);

        System.out.println(
                "Is Empty: " + languages.isEmpty()
        );
    }
}