package yeswanth.assignment;
class Cycle {
}

class Unicycle extends Cycle {

    void balance() {
        System.out.println("Unicycle balancing");
    }
}

class Bicycle extends Cycle {

    void balance() {
        System.out.println("Bicycle balancing");
    }
}

class Tricycle extends Cycle {
}


public class CycleDemo {

    public static void main(String[] args) {

        // Upcasting
        Cycle[] cycles = {
            new Unicycle(),
            new Bicycle(),
            new Tricycle()
        };

        // Cannot call balance() directly:
        // cycles[0].balance();  // Cycle doesn't have balance()

        // Downcasting
        Unicycle u = (Unicycle) cycles[0];
        u.balance();

        Bicycle b = (Bicycle) cycles[1];
        b.balance();

        // Tricycle has no balance() method
        // Tricycle t = (Tricycle) cycles[2];
        // t.balance();  // 

        // Wrong downcasting
        // Unicycle wrong = (Unicycle) cycles[2];
        // Causes ClassCastException at runtime
    }
}
