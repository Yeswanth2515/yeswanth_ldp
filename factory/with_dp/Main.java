package designpatterns.factory.with_dp;

public class Main {

    public static void main(String[] args) {

        String paymentType = "UPI";

        Payment payment =
                PaymentFactory.createPayment(paymentType);

        payment.pay(5000);
    }
}