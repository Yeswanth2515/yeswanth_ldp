package designpatterns.strategy.with_dp;

public class DeliveryService {

    private DeliveryStrategy strategy;

    public DeliveryService(DeliveryStrategy strategy) {
        this.strategy = strategy;
    }

    public void setStrategy(DeliveryStrategy strategy) {
        this.strategy = strategy;
    }

    public void calculateDeliveryCharge(double orderAmount) {

        double charge = strategy.calculateCharge(orderAmount);

        System.out.println(
            "Delivery Charge: Rs. " + charge
        );
    }
}