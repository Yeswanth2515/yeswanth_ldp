package designpatterns.factory.without_dp;

public class Main {

    public static void main(String[] args) {

        String paymentType = "UPI";

        Payment payment;

        if (paymentType.equals("UPI")) {

            payment = new UPIPayment();

        } else if (paymentType.equals("CARD")) {

            payment = new CreditCardPayment();

        } else {

            throw new IllegalArgumentException(
                    "Invalid payment type"
            );
        }

        payment.pay(5000);
    }
}