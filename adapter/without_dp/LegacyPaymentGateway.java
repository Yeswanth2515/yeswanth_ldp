package designpatterns.adapter.without_dp;

public class LegacyPaymentGateway {

    public void makePayment(double amount) {
        System.out.println(
            "Payment of " + amount +
            " made using Legacy Payment Gateway"
        );
    }
}