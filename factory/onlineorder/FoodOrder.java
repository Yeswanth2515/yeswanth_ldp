package designpatterns.factory.onlineorder;

public class FoodOrder implements OnlineOrder {

    @Override
    public void processOrder() {
        System.out.println("Processing Food Order");
    }
}