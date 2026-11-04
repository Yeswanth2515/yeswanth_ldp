package designpatterns.factory.onlineorder;

public class ClothingOrder implements OnlineOrder {

    @Override
    public void processOrder() {
        System.out.println("Processing Clothing Order");
    }
}