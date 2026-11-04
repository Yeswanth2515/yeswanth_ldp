package yeswanth.assignment.main;

import yeswanth.assignment.data.Data;
import yeswanth.assignment.singleton.Singleton;

public class Main {

    public static void main(String[] args) {

        // Object of first class
        Data data = new Data();

        data.printVariables();
        data.printLocalVariables();


        // Object of second class using static method
        Singleton obj =
                Singleton.initialize("Hello Java");

        obj.printString();
    }
}
