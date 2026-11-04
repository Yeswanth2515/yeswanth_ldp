package yeswanth.assignment;
abstract class Rodent {

    Rodent() {
        System.out.println("Rodent constructor");
    }

    abstract void eat();
    abstract void sleep();
    abstract void sound();
}


class Mouse extends Rodent {

    Mouse() {
        System.out.println("Mouse constructor");
    }

    void eat() {
        System.out.println("Mouse eats grains");
    }

    void sleep() {
        System.out.println("Mouse sleeps in small spaces");
    }

    void sound() {
        System.out.println("Mouse squeaks");
    }
}


class Gerbil extends Rodent {

    Gerbil() {
        System.out.println("Gerbil constructor");
    }

    void eat() {
        System.out.println("Gerbil eats seeds");
    }

    void sleep() {
        System.out.println("Gerbil sleeps in burrows");
    }

    void sound() {
        System.out.println("Gerbil squeaks");
    }
}


class Hamster extends Rodent {

    Hamster() {
        System.out.println("Hamster constructor");
    }

    void eat() {
        System.out.println("Hamster eats grains");
    }

    void sleep() {
        System.out.println("Hamster sleeps in its nest");
    }

    void sound() {
        System.out.println("Hamster squeaks");
    }
}


public class RodentDemo {

    public static void main(String[] args) {

        Rodent[] rodents = {
            new Mouse(),
            new Gerbil(),
            new Hamster()
        };

        for (Rodent rodent : rodents) {
            rodent.eat();
            rodent.sleep();
            rodent.sound();
            System.out.println();
        }
    }
}