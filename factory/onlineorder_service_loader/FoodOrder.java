package designpatterns.factory.onlineorder_service_loader;

public class FoodOrder implements OnlineOrder {

    @Override
    public String getOrderType() {
        return "food";
    }

    @Override
    public void processOrder() {
        System.out.println("Processing Food Order");
    }
}