package designpatterns.factory.calculator;

public class ProgrammerCalculator extends BasicCalculator {

    public int and(int a, int b) {
        return a & b;
    }

    public int or(int a, int b) {
        return a | b;
    }

    public int xor(int a, int b) {
        return a ^ b;
    }

    public int leftShift(int value, int positions) {
        return value << positions;
    }

    public int rightShift(int value, int positions) {
        return value >> positions;
    }
}