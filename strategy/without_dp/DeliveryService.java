package designpatterns.strategy.without_dp;

public class DeliveryService {

    public void calculateDeliveryCharge(String type, double orderAmount) {

        if (type.equals("standard")) {

            double charge = 50.0;
            System.out.println(
                "Standard Delivery Charge: Rs. " + charge
            );

        } else if (type.equals("express")) {

            double charge = 100.0;
            System.out.println(
                "Express Delivery Charge: Rs. " + charge
            );

        } else if (type.equals("same-day")) {

            double charge = 200.0;
            System.out.println(
                "Same-Day Delivery Charge: Rs. " + charge
            );

        } else {

            System.out.println("Invalid delivery type");
        }
    }
}