interface PaymentMethod {
    void pay(double amount);
}

class CardPayment implements PaymentMethod {
    public void pay(double amount) {
        System.out.println("Paid by card: " + amount);
    }
}

class UpiPayment implements PaymentMethod {
    public void pay(double amount) {
        System.out.println("Paid by UPI: " + amount);
    }
}

class CheckoutService {
    void checkout(PaymentMethod method, double amount) {
        method.pay(amount);
    }
}

public class Solution {
    public static void main(String[] args) {
        CheckoutService service = new CheckoutService();

        service.checkout(new CardPayment(), 1500);
        service.checkout(new UpiPayment(), 500);
    }
}