package designpatterns.strategy.with_dp;

public class StandardDeliveryStrategy implements DeliveryStrategy {

    @Override
    public double calculateCharge(double orderAmount) {
        return 50.0;
    }
}