package designpatterns.factory.onlineorder_service_loader;

public class ClothingOrder implements OnlineOrder {

    @Override
    public String getOrderType() {
        return "clothing";
    }

    @Override
    public void processOrder() {
        System.out.println("Processing Clothing Order");
    }
}