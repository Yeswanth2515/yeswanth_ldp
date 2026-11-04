package payment;

import java.math.BigDecimal;

public class UpiPayment implements PaymentMethod {
    @Override
    public boolean pay(BigDecimal amount) {
        System.out.println("Processing UPI payment of Rs. " + amount);
        System.out.println("UPI payment successful.");
        return true;
    }
}