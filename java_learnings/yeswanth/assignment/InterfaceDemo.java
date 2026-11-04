package yeswanth.assignment;
interface InterfaceA {
    void methodA1();
    void methodA2();
}

interface InterfaceB {
    void methodB1();
    void methodB2();
}

interface InterfaceC {
    void methodC1();
    void methodC2();
}


// Combines all three interfaces
interface Combined extends InterfaceA, InterfaceB, InterfaceC {
    void methodD();
}


// Concrete parent class
class ConcreteClass {

    void parentMethod() {
        System.out.println("Concrete class method");
    }
}


// Extends class + implements interface
class MyClass extends ConcreteClass implements Combined {

    public void methodA1() {
        System.out.println("A1");
    }

    public void methodA2() {
        System.out.println("A2");
    }

    public void methodB1() {
        System.out.println("B1");
    }

    public void methodB2() {
        System.out.println("B2");
    }

    public void methodC1() {
        System.out.println("C1");
    }

    public void methodC2() {
        System.out.println("C2");
    }

    public void methodD() {
        System.out.println("D");
    }
}


public class InterfaceDemo {

    static void showA(InterfaceA obj) {
        obj.methodA1();
        obj.methodA2();
    }

    static void showB(InterfaceB obj) {
        obj.methodB1();
        obj.methodB2();
    }

    static void showC(InterfaceC obj) {
        obj.methodC1();
        obj.methodC2();
    }

    static void showCombined(Combined obj) {
        obj.methodD();
    }


    public static void main(String[] args) {

        MyClass obj = new MyClass();

        showA(obj);
        showB(obj);
        showC(obj);
        showCombined(obj);
    }
}