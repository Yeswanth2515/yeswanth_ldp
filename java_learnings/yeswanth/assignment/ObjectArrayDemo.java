package yeswanth.assignment;

public class ObjectArrayDemo {

    ObjectArrayDemo(String message) {

        System.out.println(
            "Constructor called: " + message
        );
    }

    public static void main(String[] args) {

        ObjectArrayDemo[] objects =
                new ObjectArrayDemo[3];

        objects[0] =
                new ObjectArrayDemo("Object 1");

        objects[1] =
                new ObjectArrayDemo("Object 2");

        objects[2] =
                new ObjectArrayDemo("Object 3");
        System.out.println("Program finished");
    }
}
