package designpatterns.factory.without_dp;

public class CreditCardPayment implements Payment {

    @Override
    public void pay(double amount) {

        System.out.println("Paid Rs." + amount + " using Credit Card");
    }
}