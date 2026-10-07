package designpatterns.observer.with_dp;

public class MobileApp implements Observer {

    @Override
    public void update(double price) {
        System.out.println(
            "Mobile App updated: Stock price = " + price
        );
    }
}