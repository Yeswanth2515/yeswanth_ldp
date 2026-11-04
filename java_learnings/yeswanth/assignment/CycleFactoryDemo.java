package yeswanth.assignment;
interface Cycle {
    void ride();
}


// Implementations
class Unicycle implements Cycle {

    public void ride() {
        System.out.println("Riding Unicycle");
    }
}

class Bicycle implements Cycle {

    public void ride() {
        System.out.println("Riding Bicycle");
    }
}

class Tricycle implements Cycle {

    public void ride() {
        System.out.println("Riding Tricycle");
    }
}


// Factories
class UnicycleFactory {

    static Cycle create() {
        return new Unicycle();
    }
}

class BicycleFactory {

    static Cycle create() {
        return new Bicycle();
    }
}

class TricycleFactory {

    static Cycle create() {
        return new Tricycle();
    }
}


// Client
public class CycleFactoryDemo {

    public static void main(String[] args) {

        Cycle u = UnicycleFactory.create();
        Cycle b = BicycleFactory.create();
        Cycle t = TricycleFactory.create();

        u.ride();
        b.ride();
        t.ride();
    }
}