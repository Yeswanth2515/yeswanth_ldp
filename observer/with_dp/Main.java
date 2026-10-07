package designpatterns.observer.with_dp;

public class Main {

    public static void main(String[] args) {

        Stock stock = new Stock();

        Observer mobileApp = new MobileApp();
        Observer dashboard = new TradingDashboard();
        Observer alertService = new AlertService();

       
        stock.registerObserver(mobileApp);
        stock.registerObserver(dashboard);
        stock.registerObserver(alertService);

        System.out.println("First price update:");
        stock.setPrice(1000);


        stock.removeObserver(mobileApp);

        System.out.println("\nSecond price update:");
        stock.setPrice(1050);
    }
}