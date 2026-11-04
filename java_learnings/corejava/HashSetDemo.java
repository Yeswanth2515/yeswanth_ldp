package corejava;

import java.util.HashSet;

public class HashSetDemo {

    public static void main(String[] args) {

        HashSet<String> languages = new HashSet<>();

        // Adding elements
        languages.add("Java");
        languages.add("Python");
        languages.add("JavaScript");
        languages.add("C++");

        System.out.println("HashSet:");
        System.out.println(languages);


        // Duplicate element
        languages.add("Java");

        System.out.println("\nAfter adding Java again:");
        System.out.println(languages);


        // contains()
        System.out.println("\nContains Python:");
        System.out.println(languages.contains("Python"));


        // remove()
        languages.remove("C++");

        System.out.println("\nAfter removing C++:");
        System.out.println(languages);


        // size()
        System.out.println("\nSize:");
        System.out.println(languages.size());


        // Traversing
        System.out.println("\nElements:");

        for (String language : languages) {
            System.out.println(language);
        }


        // isEmpty()
        System.out.println("\nIs Empty:");
        System.out.println(languages.isEmpty());


        // clear()
        languages.clear();

        System.out.println("\nAfter clear:");
        System.out.println(languages);
    }
}