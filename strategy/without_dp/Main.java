package designpatterns.strategy.without_dp;

public class Main {

    public static void main(String[] args) {

        DeliveryService service = new DeliveryService();

        service.calculateDeliveryCharge("standard", 1000);
        service.calculateDeliveryCharge("express", 1000);
        service.calculateDeliveryCharge("same-day", 1000);
    }
}