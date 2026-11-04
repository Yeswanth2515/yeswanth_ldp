package yeswanth.assignment;
class ExceptionOne extends Exception {
}

class ExceptionTwo extends Exception {
}

class ExceptionThree extends Exception {
}


public class ErrorHandlingAssignment {

    static void test(int choice)
            throws ExceptionOne, ExceptionTwo, ExceptionThree {

        if (choice == 1)
            throw new ExceptionOne();

        if (choice == 2)
            throw new ExceptionTwo();

        if (choice == 3)
            throw new ExceptionThree();
    }


    public static void main(String[] args) {

        try {

            test(2);

        } catch (ExceptionOne | ExceptionTwo | ExceptionThree e) {

            System.out.println(
                "Caught: " + e.getClass().getSimpleName()
            );

        } finally {

            System.out.println("Finally block executed");
        }
    }
}