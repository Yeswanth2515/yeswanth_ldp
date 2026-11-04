package corejava;

import java.util.ArrayList;
import java.util.Iterator;

public class IteratorDemo {

    public static void main(String[] args) {

        ArrayList<String> users = new ArrayList<>();

        users.add("Yeswanth");
        users.add("INACTIVE");
        users.add("Rahul");
        users.add("Priya");
        users.add("INACTIVE");


        System.out.println("Original:");
        System.out.println(users);


        // Create Iterator

        Iterator<String> iterator = users.iterator();


        // Traverse collection

        System.out.println("\nTraversing:");

        while (iterator.hasNext()) {

            String user = iterator.next();

            System.out.println(user);
        }


        // Create new iterator because previous one
        // has already reached the end

        Iterator<String> removeIterator = users.iterator();


        // Remove inactive users

        while (removeIterator.hasNext()) {

            String user = removeIterator.next();

            if (user.equals("INACTIVE")) {
                removeIterator.remove();
            }
        }


        System.out.println("\nAfter removing inactive users:");

        System.out.println(users);
    }
}