package payment;

import java.math.BigDecimal;

public class CardPayment implements PaymentMethod {
    @Override
    public boolean pay(BigDecimal amount) {
        System.out.println("Processing card payment of Rs. " + amount);
        System.out.println("Card payment successful.");
        return true;
    }
}