package designpatterns.factory.with_dp;

public class PaymentFactory {

    public static Payment createPayment(String paymentType) {

        if (paymentType.equals("UPI")) {

            return new UPIPayment();

        } else if (paymentType.equals("CARD")) {

            return new CreditCardPayment();

        } else {

            throw new IllegalArgumentException(
                    "Invalid payment type"
            );
        }
    }
}