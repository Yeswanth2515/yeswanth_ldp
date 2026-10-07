package designpatterns.strategy.with_dp;

public class Main {

    public static void main(String[] args) {

        DeliveryStrategy standard =
                new StandardDeliveryStrategy();

        DeliveryService service =
                new DeliveryService(standard);

        service.calculateDeliveryCharge(1000);

        service.setStrategy(
                new ExpressDeliveryStrategy()
        );

        service.calculateDeliveryCharge(1000);

        service.setStrategy(
                new SameDayDeliveryStrategy()
        );

        service.calculateDeliveryCharge(1000);
    }
}