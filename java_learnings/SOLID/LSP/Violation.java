class Bird {
    void fly() {
        System.out.println("Bird is flying");
    }
}

class Penguin extends Bird {
    @Override
    void fly() {
        throw new UnsupportedOperationException(
            "Penguins cannot fly"
        );
    }
}

public class Violation {
    public static void main(String[] args) {
        Bird bird = new Penguin();

        try {
            bird.fly();
        } catch (UnsupportedOperationException e) {
            System.out.println(e.getMessage());
        }
    }
}