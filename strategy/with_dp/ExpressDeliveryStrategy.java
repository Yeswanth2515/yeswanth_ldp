package designpatterns.strategy.with_dp;

public class ExpressDeliveryStrategy implements DeliveryStrategy {

    @Override
    public double calculateCharge(double orderAmount) {
        return 100.0;
    }
}