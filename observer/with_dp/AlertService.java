package designpatterns.observer.with_dp;

public class AlertService implements Observer {

    @Override
    public void update(double price) {
        System.out.println(
            "Alert Service notified: Stock price = " + price
        );
    }
}