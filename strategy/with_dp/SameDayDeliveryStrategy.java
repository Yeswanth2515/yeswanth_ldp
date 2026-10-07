package designpatterns.strategy.with_dp;

public class SameDayDeliveryStrategy implements DeliveryStrategy {

    @Override
    public double calculateCharge(double orderAmount) {
        return 200.0;
    }
}