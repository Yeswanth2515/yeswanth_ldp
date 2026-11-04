package designpatterns.observer.without_dp;

public class Main {

    public static void main(String[] args) {

        Stock stock = new Stock();

        stock.setPrice(1000);
        stock.setPrice(1050);
    }
}