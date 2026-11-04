package oops;
class Parent {

    // Final method cannot be overridden

    final void display() {

        System.out.println(
            "Final method"
        );
    }
}


// Final class cannot be extended

final class Utility {

    static final double PI = 3.14159;
}


public class FinalDemo {

    public static void main(String[] args) {

        // Final variable

        final int MAX_USERS = 100;

        System.out.println(
            "Max Users: " + MAX_USERS
        );


        // Static + Final constant

        System.out.println(
            "PI: " + Utility.PI
        );


        Parent parent =
                new Parent();

        parent.display();
    }
}