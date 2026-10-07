package designpatterns.adapter.without_dp;

public class Main {

    public static void main(String[] args) {

        LegacyPaymentGateway gateway =
                new LegacyPaymentGateway();

        gateway.makePayment(1000);
    }
}