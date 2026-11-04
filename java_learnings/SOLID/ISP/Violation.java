interface OfficeMachine {
    void print();
    void scan();
    void fax();
}

class BasicPrinter implements OfficeMachine {
    public void print() {
        System.out.println("Printing document");
    }

    public void scan() {
        throw new UnsupportedOperationException(
            "Scanning is not supported"
        );
    }

    public void fax() {
        throw new UnsupportedOperationException(
            "Faxing is not supported"
        );
    }
}

public class Violation {
    public static void main(String[] args) {
        BasicPrinter printer = new BasicPrinter();
        printer.print();
    }
}