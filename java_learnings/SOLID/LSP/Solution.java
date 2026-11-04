class Bird {
    void eat() {
        System.out.println("Bird is eating");
    }
}

interface Flyable {
    void fly();
}

class Sparrow extends Bird implements Flyable {
    public void fly() {
        System.out.println("Sparrow is flying");
    }
}

class Penguin extends Bird {
    void swim() {
        System.out.println("Penguin is swimming");
    }
}

public class Solution {
    public static void main(String[] args) {
        Bird bird1 = new Sparrow();
        Bird bird2 = new Penguin();

        bird1.eat();
        bird2.eat();

        Flyable flyingBird = new Sparrow();
        flyingBird.fly();

        Penguin penguin = new Penguin();
        penguin.swim();
    }
}