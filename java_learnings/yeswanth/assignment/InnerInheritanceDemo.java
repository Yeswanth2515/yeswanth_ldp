package yeswanth.assignment;
class FirstClass {

    class FirstInnerClass {

        FirstInnerClass(String name) {
            System.out.println(
                "First inner: " + name
            );
        }
    }
}


class SecondClass {

    class SecondInnerClass
            extends FirstClass.FirstInnerClass {

        SecondInnerClass(FirstClass outer) {
            outer.super("Hello");
            System.out.println(
                "Second inner"
            );
        }
    }
}


public class InnerInheritanceDemo {

    public static void main(String[] args) {

        FirstClass first = new FirstClass();

        SecondClass second = new SecondClass();
        
        second.new SecondInnerClass(first);
    }
}
