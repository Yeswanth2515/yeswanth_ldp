package designpatterns.factory.onlineorder;


public class Main {

    static {
        OnlineOrderProcessingFactory.registerOrder(
                "food",
                FoodOrder::new
        );

        OnlineOrderProcessingFactory.registerOrder(
                "clothing",
                ClothingOrder::new
        );
    }

    public static void main(String[] args) {

        OnlineOrder foodOrder =
                OnlineOrderProcessingFactory.createOrder("food");

        foodOrder.processOrder();

        OnlineOrder clothingOrder =
                OnlineOrderProcessingFactory.createOrder("clothing");

        clothingOrder.processOrder();
    }
}