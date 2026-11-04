package corejava;

public class StringsDemo {

    public static void main(String[] args) {

        // ==========================================
        // 1. Creating Strings
        // ==========================================

        String name = "Yeswanth";
        String language = "Java";

        String message = new String("Learning Java");

        System.out.println("--- Creating Strings ---");
        System.out.println(name);
        System.out.println(language);
        System.out.println(message);


        // ==========================================
        // 2. length()
        // ==========================================

        System.out.println("\n--- length() ---");

        System.out.println("Length of name: " + name.length());


        // ==========================================
        // 3. charAt()
        // ==========================================

        System.out.println("\n--- charAt() ---");

        System.out.println("First character: " + name.charAt(0));
        System.out.println("Third character: " + name.charAt(2));


        // ==========================================
        // 4. toUpperCase() and toLowerCase()
        // ==========================================

        System.out.println("\n--- Uppercase and Lowercase ---");

        System.out.println(name.toUpperCase());
        System.out.println(name.toLowerCase());


        // ==========================================
        // 5. String Concatenation
        // ==========================================

        System.out.println("\n--- Concatenation ---");

        String firstName = "Yeswanth";
        String lastName = "Chowdary";

        String fullName = firstName + " " + lastName;

        System.out.println(fullName);

        // concat() can also be used
        System.out.println(firstName.concat(" ").concat(lastName));


        // ==========================================
        // 6. equals()
        // ==========================================

        System.out.println("\n--- equals() ---");

        String str1 = "Java";
        String str2 = "Java";
        String str3 = "Python";

        System.out.println(str1.equals(str2));
        System.out.println(str1.equals(str3));


        // ==========================================
        // 7. equalsIgnoreCase()
        // ==========================================

        System.out.println("\n--- equalsIgnoreCase() ---");

        String text1 = "JAVA";
        String text2 = "java";

        System.out.println(text1.equals(text2));
        System.out.println(text1.equalsIgnoreCase(text2));


        // ==========================================
        // 8. contains()
        // ==========================================

        System.out.println("\n--- contains() ---");

        String sentence = "I am learning Java";

        System.out.println(sentence.contains("Java"));
        System.out.println(sentence.contains("Python"));


        // ==========================================
        // 9. startsWith() and endsWith()
        // ==========================================

        System.out.println("\n--- startsWith() and endsWith() ---");

        System.out.println(sentence.startsWith("I am"));
        System.out.println(sentence.endsWith("Java"));


        // ==========================================
        // 10. indexOf()
        // ==========================================

        System.out.println("\n--- indexOf() ---");

        String technology = "Java Programming";

        System.out.println(technology.indexOf('a'));
        System.out.println(technology.indexOf("Programming"));


        // ==========================================
        // 11. lastIndexOf()
        // ==========================================

        System.out.println("\n--- lastIndexOf() ---");

        String example = "Java is a programming language";

        System.out.println(example.lastIndexOf('a'));


        // ==========================================
        // 12. substring()
        // ==========================================

        System.out.println("\n--- substring() ---");

        String course = "Java Programming";

        System.out.println(course.substring(5));
        System.out.println(course.substring(0, 4));


        // ==========================================
        // 13. replace()
        // ==========================================

        System.out.println("\n--- replace() ---");

        String oldText = "I like Python";

        String newText = oldText.replace("Python", "Java");

        System.out.println(oldText);
        System.out.println(newText);


        // ==========================================
        // 14. trim()
        // ==========================================

        System.out.println("\n--- trim() ---");

        String spaces = "   Hello Java   ";

        System.out.println("Before: [" + spaces + "]");
        System.out.println("After: [" + spaces.trim() + "]");


        // ==========================================
        // 15. isEmpty()
        // ==========================================

        System.out.println("\n--- isEmpty() ---");

        String emptyString = "";
        String nonEmptyString = "Java";

        System.out.println(emptyString.isEmpty());
        System.out.println(nonEmptyString.isEmpty());


        // ==========================================
        // 16. isBlank()
        // ==========================================

        System.out.println("\n--- isBlank() ---");

        String blankString = "   ";

        System.out.println(blankString.isEmpty());
        System.out.println(blankString.isBlank());


        // ==========================================
        // 17. compareTo()
        // ==========================================

        System.out.println("\n--- compareTo() ---");

        System.out.println("Apple".compareTo("Apple"));
        System.out.println("Apple".compareTo("Banana"));
        System.out.println("Banana".compareTo("Apple"));


        // ==========================================
        // 18. split()
        // ==========================================

        System.out.println("\n--- split() ---");

        String fruits = "Apple,Banana,Mango";

        String[] fruitArray = fruits.split(",");

        for (String fruit : fruitArray) {
            System.out.println(fruit);
        }


        // ==========================================
        // 19. String.valueOf()
        // ==========================================

        System.out.println("\n--- valueOf() ---");

        int age = 22;

        String ageString = String.valueOf(age);

        System.out.println(ageString);


        // ==========================================
        // 20. String.join()
        // ==========================================

        System.out.println("\n--- join() ---");

        String joined = String.join("-", "Java", "Python", "JavaScript");

        System.out.println(joined);


        // ==========================================
        // 21. repeat()
        // ==========================================

        System.out.println("\n--- repeat() ---");

        String word = "Java ";

        System.out.println(word.repeat(3));


        // ==========================================
        // 22. toCharArray()
        // ==========================================

        System.out.println("\n--- toCharArray() ---");

        String programmingLanguage = "Java";

        char[] characters = programmingLanguage.toCharArray();

        for (char character : characters) {
            System.out.println(character);
        }
    }
}