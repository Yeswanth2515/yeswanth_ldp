package yeswanth.assignment.data;

public class Data {

    int number;
    char character;

    // Instance variables get default values automatically
    public void printVariables() {
        System.out.println("int: " + number);
        System.out.println("char: " + character);
    }

    /*
    This is NOT possible in Java.

    Local variables do not receive default values.
    They must be initialized before they are used.

    public void printLocalVariables() {
        int x;
        char y;

        System.out.println(x);  // Compilation error
        System.out.println(y);  // Compilation error
    }
    */

    public void printLocalVariables() {

        int x = 10;
        char y = 'A';

        System.out.println("Local int: " + x);
        System.out.println("Local char: " + y);
    }
}