package designpatterns.observer.without_dp;

public class Stock {

    private double price;

    public void setPrice(double price) {
        this.price = price;

        System.out.println("Stock price changed to: " + price);

        System.out.println("Mobile App updated");
        System.out.println("Trading Dashboard updated");
        System.out.println("Alert Service notified");
    }
}