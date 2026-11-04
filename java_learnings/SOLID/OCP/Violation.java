class PaymentService {
    void pay(String type, double amount) {
        if (type.equals("CARD")) {
            System.out.println("Paid by card: " + amount);
        } else if (type.equals("UPI")) {
            System.out.println("Paid by UPI: " + amount);
        } else {
            System.out.println("Unsupported payment type");
        }
    }
}

public class Violation {
    public static void main(String[] args) {
        PaymentService service = new PaymentService();

        service.pay("CARD", 1500);
        service.pay("UPI", 500);
    }
}