package designpatterns.observer.with_dp;

public class TradingDashboard implements Observer {

    @Override
    public void update(double price) {
        System.out.println(
            "Trading Dashboard updated: Stock price = " + price
        );
    }
}