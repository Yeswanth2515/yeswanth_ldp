package yeswanth.assignment.singleton;

public class Singleton {

    String text;

    public static Singleton initialize(String value) {

        Singleton obj = new Singleton();

        obj.text = value;

        return obj;
    }

    public void printString() {

        System.out.println("String: " + text);
    }
}
