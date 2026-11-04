package designpatterns.factory.with_dp;

public class CreditCardPayment implements Payment {

    @Override
    public void pay(double amount) {

        System.out.println("Paid Rs." + amount + " using Credit Card");
    }
}