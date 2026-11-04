package designpatterns.factory.onlineorder_service_loader;

public class ElectronicsOrder implements OnlineOrder {

    @Override
    public String getOrderType() {
        return "electronics";
    }

    @Override
    public void processOrder() {
        System.out.println("Processing Electronics Order");
    }
}