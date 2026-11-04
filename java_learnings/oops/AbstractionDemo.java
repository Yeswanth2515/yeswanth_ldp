package oops;
// ==========================================
// ABSTRACT CLASS
// ==========================================

abstract class Animal {

    // Abstract method
    abstract void sound();


    // Concrete / normal method
    void sleep() {

        System.out.println(
            "Animal is sleeping"
        );
    }
}


// ==========================================
// CHILD CLASS
// ==========================================

class Dog extends Animal {

    // Implementing abstract method
    @Override
    void sound() {

        System.out.println(
            "Dog barks"
        );
    }
}


// ==========================================
// MAIN CLASS
// ==========================================

public class AbstractionDemo {

    public static void main(String[] args) {


        // Create child object

        Dog dog = new Dog();


        // Implemented abstract method

        dog.sound();


        // Normal method inherited
        // from abstract class

        dog.sleep();
    }
}